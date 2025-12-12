from fastapi import FastAPI, APIRouter, Request, HTTPException, Response
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from datetime import datetime, timezone, timedelta
import uuid
from typing import List, Optional
import bcrypt

# Import des modèles et helpers
from models import *
from auth_helper import (
    create_jwt_token, 
    get_current_user, 
    get_optional_user,
    exchange_google_session,
    require_admin
)
from seed_data import (
    CATEGORIES_SEED,
    PRODUCTS_SEED,
    PROMO_CODES_SEED,
    REVIEWS_SEED,
    USERS_SEED
)

# Stripe Integration
from emergentintegrations.payments.stripe.checkout import StripeCheckout, CheckoutSessionRequest, CheckoutSessionResponse, CheckoutStatusResponse

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Stripe
STRIPE_API_KEY = os.environ.get('STRIPE_API_KEY', 'sk_test_emergent')

# Create the main app without a prefix
app = FastAPI(title="L'Éclat Doux API", version="1.0.0")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ==================== SEED ENDPOINT ====================
@api_router.post("/seed")
async def seed_database():
    """Peupler la base de données avec des données de démo"""
    try:
        # Clear existing data
        await db.categories.delete_many({})
        await db.products.delete_many({})
        await db.promo_codes.delete_many({})
        await db.reviews.delete_many({})
        await db.users.delete_many({})
        
        # Insert seed data
        await db.categories.insert_many(CATEGORIES_SEED)
        await db.products.insert_many(PRODUCTS_SEED)
        await db.promo_codes.insert_many(PROMO_CODES_SEED)
        await db.reviews.insert_many(REVIEWS_SEED)
        await db.users.insert_many(USERS_SEED)
        
        return {
            "message": "Base de données peuplée avec succès",
            "counts": {
                "categories": len(CATEGORIES_SEED),
                "products": len(PRODUCTS_SEED),
                "promo_codes": len(PROMO_CODES_SEED),
                "reviews": len(REVIEWS_SEED),
                "users": len(USERS_SEED)
            }
        }
    except Exception as e:
        logger.error(f"Seed error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== AUTH ROUTES ====================
@api_router.post("/auth/google/callback")
async def google_oauth_callback(request: GoogleOAuthRequest, response: Response):
    """Échanger un session_id Google OAuth contre un session_token"""
    try:
        # Échanger le session_id
        google_data = await exchange_google_session(request.session_id)
        
        # Créer ou récupérer l'utilisateur
        user_doc = await db.users.find_one(
            {"email": google_data["email"]},
            {"_id": 0}
        )
        
        if not user_doc:
            # Créer nouvel utilisateur
            user_id = f"user_{uuid.uuid4().hex[:12]}"
            user_doc = {
                "user_id": user_id,
                "email": google_data["email"],
                "name": google_data["name"],
                "picture": google_data.get("picture"),
                "role": "customer",
                "addresses": [],
                "wishlist": [],
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            await db.users.insert_one(user_doc)
        
        # Créer session token
        session_token = create_jwt_token(
            user_doc["user_id"],
            user_doc["email"],
            user_doc["role"]
        )
        
        # Sauvegarder session en DB
        session_id = f"sess_{uuid.uuid4().hex[:12]}"
        session_doc = {
            "session_id": session_id,
            "user_id": user_doc["user_id"],
            "session_token": session_token,
            "expires_at": (datetime.now(timezone.utc) + timedelta(days=7)).isoformat(),
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        await db.user_sessions.insert_one(session_doc)
        
        # Définir le cookie
        response.set_cookie(
            key="session_token",
            value=session_token,
            httponly=True,
            secure=True,
            samesite="none",
            max_age=7*24*60*60,
            path="/"
        )
        
        return {
            "user": {
                "user_id": user_doc["user_id"],
                "email": user_doc["email"],
                "name": user_doc["name"],
                "picture": user_doc.get("picture"),
                "role": user_doc["role"]
            },
            "session_token": session_token
        }
    except Exception as e:
        logger.error(f"Google OAuth error: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.get("/auth/me")
async def get_me(request: Request):
    """Récupérer l'utilisateur actuel"""
    user = await get_current_user(request, db)
    return {
        "user_id": user["user_id"],
        "email": user["email"],
        "name": user["name"],
        "picture": user.get("picture"),
        "role": user["role"],
        "addresses": user.get("addresses", []),
        "wishlist": user.get("wishlist", [])
    }

@api_router.post("/auth/logout")
async def logout(request: Request, response: Response):
    """Déconnexion"""
    try:
        user = await get_current_user(request, db)
        # Supprimer la session
        session_token = request.cookies.get('session_token')
        if session_token:
            await db.user_sessions.delete_one({"session_token": session_token})
        
        response.delete_cookie("session_token", path="/")
        return {"message": "Déconnexion réussie"}
    except:
        return {"message": "Déconnexion réussie"}


# ==================== CATEGORIES ROUTES ====================
@api_router.get("/categories", response_model=List[Category])
async def get_categories():
    """Liste des catégories"""
    categories = await db.categories.find({"active": True}, {"_id": 0}).sort("order", 1).to_list(100)
    return categories

@api_router.get("/categories/{category_id}", response_model=Category)
async def get_category(category_id: str):
    """Détails d'une catégorie"""
    category = await db.categories.find_one({"category_id": category_id}, {"_id": 0})
    if not category:
        raise HTTPException(status_code=404, detail="Catégorie non trouvée")
    return category


# ==================== PRODUCTS ROUTES ====================
@api_router.get("/products", response_model=List[Product])
async def get_products(
    category_id: Optional[str] = None,
    featured: Optional[bool] = None,
    tag: Optional[str] = None,
    search: Optional[str] = None,
    sort: str = "featured",
    limit: int = 20,
    skip: int = 0
):
    """Liste des produits avec filtres"""
    query = {"active": True}
    
    if category_id:
        query["category_id"] = category_id
    if featured is not None:
        query["featured"] = featured
    if tag:
        query["tags"] = tag
    if search:
        query["$or"] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}},
            {"tags": {"$regex": search, "$options": "i"}}
        ]
    
    # Tri
    sort_options = {
        "featured": [("featured", -1), ("created_at", -1)],
        "price_asc": [("price", 1)],
        "price_desc": [("price", -1)],
        "newest": [("created_at", -1)],
        "rating": [("rating", -1), ("reviews_count", -1)]
    }
    sort_criteria = sort_options.get(sort, [("featured", -1)])
    
    products = await db.products.find(query, {"_id": 0}).sort(sort_criteria).skip(skip).limit(limit).to_list(limit)
    return products

@api_router.get("/products/featured", response_model=List[Product])
async def get_featured_products(limit: int = 8):
    """Produits mis en avant"""
    products = await db.products.find(
        {"active": True, "featured": True},
        {"_id": 0}
    ).sort("rating", -1).limit(limit).to_list(limit)
    return products

@api_router.get("/products/slug/{slug}", response_model=Product)
async def get_product_by_slug(slug: str):
    """Détails produit par slug"""
    product = await db.products.find_one({"slug": slug, "active": True}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Produit non trouvé")
    return product

@api_router.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: str):
    """Détails produit"""
    product = await db.products.find_one({"product_id": product_id}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Produit non trouvé")
    return product


# ==================== CART ROUTES ====================
@api_router.get("/cart")
async def get_cart(request: Request):
    """Récupérer le panier actuel"""
    user = await get_optional_user(request, db)
    
    if user:
        # Panier utilisateur connecté
        cart = await db.carts.find_one({"user_id": user["user_id"]}, {"_id": 0})
    else:
        # Panier guest via session_id du frontend
        session_id = request.headers.get("X-Session-ID")
        if not session_id:
            return {"items": [], "total": 0.0}
        cart = await db.carts.find_one({"session_id": session_id, "user_id": None}, {"_id": 0})
    
    if not cart:
        return {"items": [], "total": 0.0}
    
    return cart

@api_router.post("/cart/items")
async def add_to_cart(request: Request, item: AddToCartRequest):
    """Ajouter un produit au panier"""
    user = await get_optional_user(request, db)
    
    # Vérifier le produit
    product = await db.products.find_one({"product_id": item.product_id}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Produit non trouvé")
    
    # Trouver la variante
    variant = next((v for v in product["variants"] if v["variant_id"] == item.variant_id), None)
    if not variant:
        raise HTTPException(status_code=404, detail="Variante non trouvée")
    
    # Vérifier le stock
    if variant["stock"] < item.quantity:
        raise HTTPException(status_code=400, detail="Stock insuffisant")
    
    # Récupérer ou créer le panier
    if user:
        cart = await db.carts.find_one({"user_id": user["user_id"]}, {"_id": 0})
        query = {"user_id": user["user_id"]}
    else:
        session_id = request.headers.get("X-Session-ID", f"guest_{uuid.uuid4().hex[:12]}")
        cart = await db.carts.find_one({"session_id": session_id, "user_id": None}, {"_id": 0})
        query = {"session_id": session_id, "user_id": None}
    
    if not cart:
        cart = {
            "cart_id": f"cart_{uuid.uuid4().hex[:12]}",
            "user_id": user["user_id"] if user else None,
            "session_id": None if user else request.headers.get("X-Session-ID", f"guest_{uuid.uuid4().hex[:12]}"),
            "items": [],
            "promo_code": None,
            "discount_amount": 0.0,
            "subtotal": 0.0,
            "shipping_cost": 0.0,
            "tax_amount": 0.0,
            "total": 0.0,
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    
    # Ajouter ou mettre à jour l'item
    existing_item = next((i for i in cart["items"] if i["product_id"] == item.product_id and i["variant_id"] == item.variant_id), None)
    if existing_item:
        existing_item["quantity"] += item.quantity
    else:
        cart["items"].append({
            "product_id": item.product_id,
            "variant_id": item.variant_id,
            "quantity": item.quantity,
            "price": variant["price"]
        })
    
    # Recalculer totaux
    cart["subtotal"] = sum(i["price"] * i["quantity"] for i in cart["items"])
    cart["shipping_cost"] = 4.90 if cart["subtotal"] < 50 else 0.0
    cart["tax_amount"] = cart["subtotal"] * 0.20  # TVA 20%
    cart["total"] = cart["subtotal"] + cart["shipping_cost"] + cart["tax_amount"] - cart["discount_amount"]
    cart["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    # Sauvegarder
    await db.carts.update_one(query, {"$set": cart}, upsert=True)
    
    return cart

@api_router.put("/cart/items/{product_id}/{variant_id}")
async def update_cart_item(request: Request, product_id: str, variant_id: str, update: UpdateCartItemRequest):
    """Modifier quantité d'un item"""
    user = await get_optional_user(request, db)
    
    if user:
        cart = await db.carts.find_one({"user_id": user["user_id"]}, {"_id": 0})
        query = {"user_id": user["user_id"]}
    else:
        session_id = request.headers.get("X-Session-ID")
        if not session_id:
            raise HTTPException(status_code=404, detail="Panier non trouvé")
        cart = await db.carts.find_one({"session_id": session_id, "user_id": None}, {"_id": 0})
        query = {"session_id": session_id, "user_id": None}
    
    if not cart:
        raise HTTPException(status_code=404, detail="Panier non trouvé")
    
    # Trouver l'item
    item = next((i for i in cart["items"] if i["product_id"] == product_id and i["variant_id"] == variant_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item non trouvé dans le panier")
    
    if update.quantity <= 0:
        cart["items"] = [i for i in cart["items"] if not (i["product_id"] == product_id and i["variant_id"] == variant_id)]
    else:
        item["quantity"] = update.quantity
    
    # Recalculer
    cart["subtotal"] = sum(i["price"] * i["quantity"] for i in cart["items"])
    cart["shipping_cost"] = 4.90 if cart["subtotal"] < 50 else 0.0
    cart["tax_amount"] = cart["subtotal"] * 0.20
    cart["total"] = cart["subtotal"] + cart["shipping_cost"] + cart["tax_amount"] - cart["discount_amount"]
    cart["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    await db.carts.update_one(query, {"$set": cart})
    
    return cart

@api_router.delete("/cart/items/{product_id}/{variant_id}")
async def remove_from_cart(request: Request, product_id: str, variant_id: str):
    """Retirer un produit du panier"""
    return await update_cart_item(request, product_id, variant_id, UpdateCartItemRequest(quantity=0))

@api_router.post("/cart/apply-promo")
async def apply_promo_code(request: Request, promo_request: ApplyPromoRequest):
    """Appliquer un code promo"""
    user = await get_optional_user(request, db)
    
    if user:
        cart = await db.carts.find_one({"user_id": user["user_id"]}, {"_id": 0})
        query = {"user_id": user["user_id"]}
    else:
        session_id = request.headers.get("X-Session-ID")
        if not session_id:
            raise HTTPException(status_code=404, detail="Panier non trouvé")
        cart = await db.carts.find_one({"session_id": session_id, "user_id": None}, {"_id": 0})
        query = {"session_id": session_id, "user_id": None}
    
    if not cart:
        raise HTTPException(status_code=404, detail="Panier non trouvé")
    
    # Vérifier le code promo
    promo = await db.promo_codes.find_one({"code": promo_request.promo_code.upper(), "active": True}, {"_id": 0})
    if not promo:
        raise HTTPException(status_code=404, detail="Code promo invalide")
    
    # Vérifier la validité
    now = datetime.now(timezone.utc)
    valid_from = datetime.fromisoformat(promo["valid_from"])
    valid_until = datetime.fromisoformat(promo["valid_until"])
    
    if now < valid_from or now > valid_until:
        raise HTTPException(status_code=400, detail="Code promo expiré")
    
    # Vérifier minimum d'achat
    if cart["subtotal"] < promo["min_purchase"]:
        raise HTTPException(status_code=400, detail=f"Minimum d'achat {promo['min_purchase']}€ requis")
    
    # Calculer la réduction
    if promo["type"] == "percentage":
        discount = cart["subtotal"] * (promo["value"] / 100)
    else:
        discount = promo["value"]
    
    if promo.get("max_discount"):
        discount = min(discount, promo["max_discount"])
    
    cart["promo_code"] = promo["code"]
    cart["discount_amount"] = discount
    cart["total"] = cart["subtotal"] + cart["shipping_cost"] + cart["tax_amount"] - discount
    cart["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    await db.carts.update_one(query, {"$set": cart})
    
    return cart


# ==================== PAYMENT ROUTES ====================
@api_router.post("/payments/checkout/session")
async def create_checkout_session(request: Request):
    """Créer une session Stripe checkout"""
    user = await get_optional_user(request, db)
    
    # Récupérer le panier
    if user:
        cart = await db.carts.find_one({"user_id": user["user_id"]}, {"_id": 0})
    else:
        session_id = request.headers.get("X-Session-ID")
        if not session_id:
            raise HTTPException(status_code=400, detail="Panier non trouvé")
        cart = await db.carts.find_one({"session_id": session_id, "user_id": None}, {"_id": 0})
    
    if not cart or not cart["items"]:
        raise HTTPException(status_code=400, detail="Panier vide")
    
    # Créer la transaction
    transaction_id = f"txn_{uuid.uuid4().hex[:12]}"
    
    # URLs de succès/annulation
    body = await request.json()
    host_url = body.get("host_url", str(request.base_url).rstrip("/"))
    success_url = f"{host_url}/commande/confirmation?session_id={{{{CHECKOUT_SESSION_ID}}}}"
    cancel_url = f"{host_url}/panier"
    
    # Initialiser Stripe
    webhook_url = f"{host_url}/api/payments/webhook/stripe"
    stripe_checkout = StripeCheckout(api_key=STRIPE_API_KEY, webhook_url=webhook_url)
    
    # Créer la session
    checkout_request = CheckoutSessionRequest(
        amount=float(cart["total"]),
        currency="eur",
        success_url=success_url,
        cancel_url=cancel_url,
        metadata={
            "transaction_id": transaction_id,
            "user_id": user["user_id"] if user else "guest",
            "email": user["email"] if user else body.get("email", ""),
            "cart_id": cart["cart_id"]
        }
    )
    
    session = await stripe_checkout.create_checkout_session(checkout_request)
    
    # Sauvegarder la transaction
    transaction_doc = {
        "transaction_id": transaction_id,
        "order_id": None,
        "user_id": user["user_id"] if user else None,
        "stripe_session_id": session.session_id,
        "stripe_payment_intent_id": None,
        "amount": cart["total"],
        "currency": "eur",
        "status": "pending",
        "payment_method": None,
        "metadata": checkout_request.metadata,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    await db.payment_transactions.insert_one(transaction_doc)
    
    return {
        "url": session.url,
        "session_id": session.session_id
    }

@api_router.get("/payments/checkout/status/{session_id}")
async def get_checkout_status(session_id: str):
    """Vérifier le statut d'un paiement"""
    stripe_checkout = StripeCheckout(api_key=STRIPE_API_KEY, webhook_url="")
    status = await stripe_checkout.get_checkout_status(session_id)
    
    # Mettre à jour la transaction
    if status.payment_status == "paid":
        transaction = await db.payment_transactions.find_one({"stripe_session_id": session_id}, {"_id": 0})
        
        if transaction and transaction["status"] != "paid":
            # Créer la commande si pas encore fait
            if not transaction.get("order_id"):
                order_id = await create_order_from_transaction(transaction)
                await db.payment_transactions.update_one(
                    {"transaction_id": transaction["transaction_id"]},
                    {"$set": {
                        "status": "paid",
                        "order_id": order_id,
                        "payment_method": "card",
                        "updated_at": datetime.now(timezone.utc).isoformat()
                    }}
                )
    
    return status

async def create_order_from_transaction(transaction: Dict) -> str:
    """Créer une commande à partir d'une transaction payée"""
    # Récupérer le panier
    cart_id = transaction["metadata"].get("cart_id")
    cart = await db.carts.find_one({"cart_id": cart_id}, {"_id": 0})
    
    if not cart:
        raise HTTPException(status_code=404, detail="Panier non trouvé")
    
    # Récupérer les détails des produits
    order_items = []
    for item in cart["items"]:
        product = await db.products.find_one({"product_id": item["product_id"]}, {"_id": 0})
        variant = next(v for v in product["variants"] if v["variant_id"] == item["variant_id"])
        
        order_items.append({
            "product_id": item["product_id"],
            "variant_id": item["variant_id"],
            "name": product["name"],
            "variant_name": variant["name"],
            "quantity": item["quantity"],
            "price": item["price"],
            "subtotal": item["price"] * item["quantity"],
            "image_url": product["images"][0] if product["images"] else ""
        })
    
    # Créer la commande
    order_id = f"ord_{uuid.uuid4().hex[:12]}"
    order_number = f"ORD-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
    
    order_doc = {
        "order_id": order_id,
        "order_number": order_number,
        "user_id": transaction["user_id"] or "guest",
        "email": transaction["metadata"].get("email", ""),
        "status": "processing",
        "payment_status": "paid",
        "items": order_items,
        "billing_address": {},
        "shipping_address": {},
        "shipping_method": {
            "name": "Colissimo Standard",
            "carrier": "colissimo",
            "price": cart["shipping_cost"],
            "estimated_days": "2-3 jours"
        },
        "promo_code": cart.get("promo_code"),
        "discount_amount": cart["discount_amount"],
        "subtotal": cart["subtotal"],
        "shipping_cost": cart["shipping_cost"],
        "tax_amount": cart["tax_amount"],
        "total": cart["total"],
        "notes": None,
        "tracking_number": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    
    await db.orders.insert_one(order_doc)
    
    # Mettre à jour les stocks
    for item in cart["items"]:
        await db.products.update_one(
            {"product_id": item["product_id"], "variants.variant_id": item["variant_id"]},
            {"$inc": {"variants.$.stock": -item["quantity"]}}
        )
    
    # Vider le panier
    await db.carts.delete_one({"cart_id": cart_id})
    
    return order_id

@api_router.post("/payments/webhook/stripe")
async def stripe_webhook(request: Request):
    """Webhook Stripe pour les événements de paiement"""
    try:
        body = await request.body()
        signature = request.headers.get("Stripe-Signature", "")
        
        stripe_checkout = StripeCheckout(api_key=STRIPE_API_KEY, webhook_url="")
        webhook_response = await stripe_checkout.handle_webhook(body, signature)
        
        # Log l'événement
        logger.info(f"Stripe webhook: {webhook_response.event_type} - {webhook_response.session_id}")
        
        return {"received": True}
    except Exception as e:
        logger.error(f"Webhook error: {e}")
        return {"received": False, "error": str(e)}


# ==================== ORDERS ROUTES ====================
@api_router.get("/orders")
async def get_user_orders(request: Request):
    """Liste des commandes de l'utilisateur"""
    user = await get_current_user(request, db)
    orders = await db.orders.find({"user_id": user["user_id"]}, {"_id": 0}).sort("created_at", -1).to_list(100)
    return orders

@api_router.get("/orders/{order_id}")
async def get_order(request: Request, order_id: str):
    """Détails d'une commande"""
    user = await get_current_user(request, db)
    order = await db.orders.find_one({"order_id": order_id, "user_id": user["user_id"]}, {"_id": 0})
    if not order:
        raise HTTPException(status_code=404, detail="Commande non trouvée")
    return order


# ==================== REVIEWS ROUTES ====================
@api_router.get("/reviews/product/{product_id}")
async def get_product_reviews(product_id: str):
    """Avis d'un produit"""
    reviews = await db.reviews.find(
        {"product_id": product_id, "status": "approved"},
        {"_id": 0}
    ).sort("created_at", -1).to_list(100)
    return reviews


# ==================== WISHLIST ROUTES ====================
@api_router.post("/wishlist/{product_id}")
async def add_to_wishlist(request: Request, product_id: str):
    """Ajouter aux favoris"""
    user = await get_current_user(request, db)
    
    await db.users.update_one(
        {"user_id": user["user_id"]},
        {"$addToSet": {"wishlist": product_id}}
    )
    
    return {"message": "Ajouté aux favoris"}

@api_router.delete("/wishlist/{product_id}")
async def remove_from_wishlist(request: Request, product_id: str):
    """Retirer des favoris"""
    user = await get_current_user(request, db)
    
    await db.users.update_one(
        {"user_id": user["user_id"]},
        {"$pull": {"wishlist": product_id}}
    )
    
    return {"message": "Retiré des favoris"}


# ==================== ADMIN ROUTES ====================
@api_router.get("/admin/dashboard")
async def admin_dashboard(request: Request):
    """KPI du dashboard admin"""
    user = await get_current_user(request, db)
    require_admin(user)
    
    # Total commandes
    total_orders = await db.orders.count_documents({})
    
    # CA total
    pipeline = [
        {"$group": {"_id": None, "total_revenue": {"$sum": "$total"}}}
    ]
    revenue_result = await db.orders.aggregate(pipeline).to_list(1)
    total_revenue = revenue_result[0]["total_revenue"] if revenue_result else 0
    
    # Panier moyen
    avg_order = total_revenue / total_orders if total_orders > 0 else 0
    
    # Commandes aujourd'hui
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    orders_today = await db.orders.count_documents({
        "created_at": {"$gte": today.isoformat()}
    })
    
    return {
        "total_orders": total_orders,
        "total_revenue": round(total_revenue, 2),
        "average_order_value": round(avg_order, 2),
        "orders_today": orders_today
    }

@api_router.get("/admin/orders")
async def admin_get_orders(request: Request, status: Optional[str] = None):
    """Liste toutes les commandes (admin)"""
    user = await get_current_user(request, db)
    require_admin(user)
    
    query = {}
    if status:
        query["status"] = status
    
    orders = await db.orders.find(query, {"_id": 0}).sort("created_at", -1).to_list(200)
    return orders


# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
