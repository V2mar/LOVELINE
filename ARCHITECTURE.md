# Architecture E-Commerce Cosmétiques Premium "L'Éclat Doux"

## 📋 Vue d'ensemble

Plateforme e-commerce complète pour cosmétiques premium avec design rose poudré, blanc et gold.

## 🛠 Stack Technique

- **Backend**: FastAPI + Python 3.11
- **Frontend**: React 19 + React Router v7
- **Base de données**: MongoDB (Motor async)
- **Auth**: JWT + Emergent Google OAuth
- **Paiement**: Stripe (Payment Intents + Webhooks)
- **Emails**: Templates HTML automatiques
- **Styling**: TailwindCSS + Framer Motion
- **Components**: Shadcn/UI (customisés)

## 🎨 Design System "L'Éclat Doux"

### Palette de couleurs
- **Primary**: #F8E7E7 (Rose poudré)
- **Secondary**: #FFFFFF (Blanc)
- **Accent**: #D4AF37 (Gold - uniquement bordures/icônes)
- **Text**: #2D2D2D (Charcoal)

### Typographie
- **Headings**: Playfair Display (Serif, élégant)
- **Body**: Manrope (Sans-serif, lisible)

### Composants clés
- Boutons pill-shaped avec hover scale
- Cartes produits avec rounded-2xl
- Glassmorphism header
- Animations Framer Motion subtiles

## 📁 Structure du Projet

```
/app
├── backend/
│   ├── server.py                 # FastAPI principal
│   ├── models/
│   │   ├── user.py              # User, Session
│   │   ├── product.py           # Product, Category, Variant
│   │   ├── order.py             # Order, OrderItem
│   │   ├── payment.py           # PaymentTransaction
│   │   ├── cart.py              # Cart, CartItem
│   │   └── promo.py             # PromoCode
│   ├── routes/
│   │   ├── auth.py              # Auth endpoints (JWT + Google OAuth)
│   │   ├── products.py          # CRUD produits
│   │   ├── categories.py        # CRUD catégories
│   │   ├── cart.py              # Gestion panier
│   │   ├── orders.py            # Gestion commandes
│   │   ├── payments.py          # Stripe checkout
│   │   ├── admin.py             # Dashboard admin
│   │   └── webhooks.py          # Stripe webhooks
│   ├── utils/
│   │   ├── auth_helper.py       # JWT validation, Google OAuth
│   │   ├── email_templates.py   # Templates emails
│   │   └── pdf_generator.py     # Factures PDF
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   ├── index.css
│   │   ├── components/
│   │   │   ├── ui/              # Shadcn components
│   │   │   ├── layout/
│   │   │   │   ├── Header.js
│   │   │   │   ├── Footer.js
│   │   │   │   └── Layout.js
│   │   │   ├── home/
│   │   │   │   ├── Hero.js
│   │   │   │   ├── BestSellers.js
│   │   │   │   ├── Routine.js
│   │   │   │   └── Testimonials.js
│   │   │   ├── products/
│   │   │   │   ├── ProductCard.js
│   │   │   │   ├── ProductGrid.js
│   │   │   │   ├── ProductFilters.js
│   │   │   │   ├── ProductDetails.js
│   │   │   │   └── ProductGallery.js
│   │   │   ├── cart/
│   │   │   │   ├── CartDrawer.js
│   │   │   │   ├── CartItem.js
│   │   │   │   └── CartSummary.js
│   │   │   ├── checkout/
│   │   │   │   ├── CheckoutForm.js
│   │   │   │   ├── AddressForm.js
│   │   │   │   ├── ShippingOptions.js
│   │   │   │   └── OrderSummary.js
│   │   │   ├── account/
│   │   │   │   ├── Profile.js
│   │   │   │   ├── OrderHistory.js
│   │   │   │   ├── Wishlist.js
│   │   │   │   └── AddressBook.js
│   │   │   ├── admin/
│   │   │   │   ├── Dashboard.js
│   │   │   │   ├── ProductManager.js
│   │   │   │   ├── OrderManager.js
│   │   │   │   ├── CustomerManager.js
│   │   │   │   └── PromoManager.js
│   │   │   └── auth/
│   │   │       ├── AuthCallback.js
│   │   │       ├── Login.js
│   │   │       └── Register.js
│   │   ├── pages/
│   │   │   ├── Home.js
│   │   │   ├── Catalog.js
│   │   │   ├── ProductPage.js
│   │   │   ├── Cart.js
│   │   │   ├── Checkout.js
│   │   │   ├── Account.js
│   │   │   ├── AdminDashboard.js
│   │   │   └── Legal.js
│   │   ├── hooks/
│   │   │   ├── useCart.js
│   │   │   ├── useAuth.js
│   │   │   └── useProducts.js
│   │   └── utils/
│   │       ├── api.js           # Axios instance
│   │       └── constants.js
│   ├── package.json
│   └── .env
│
└── design_guidelines.json
```

## 🔐 Authentification

### JWT + Google OAuth (Emergent)
- **Session Token**: 7 jours (httpOnly cookie)
- **Rôles**: customer, staff, admin
- **Google OAuth**: Via Emergent Auth (redirect → session_id → exchange → cookie)

### Flow d'authentification
1. Utilisateur clique "Se connecter avec Google"
2. Redirect vers `https://auth.emergentagent.com/?redirect={app_url}/dashboard`
3. Google Auth → Redirect avec `session_id` dans URL fragment
4. Frontend exchange `session_id` → `session_token` (backend)
5. Backend stocke session + crée cookie httpOnly
6. Redirect vers dashboard avec user data

## 💳 Paiement Stripe

### Integration emergentintegrations
- **Payment Intents** pour checkout flexible
- **Webhooks** pour confirmation paiement
- **Support**: Cards, Apple Pay, Google Pay
- **Monnaie**: EUR uniquement
- **TVA**: Configurable par zone

### Flow de paiement
1. Frontend: User clique "Passer commande"
2. Backend: Crée checkout session Stripe + sauvegarde transaction (status: pending)
3. Frontend: Redirect vers Stripe Checkout
4. Stripe: User paie → Redirect success_url avec session_id
5. Frontend: Poll status payment via backend
6. Backend: Vérifie status → Update transaction → Crée commande → Email confirmation
7. Webhook: Stripe envoie event → Backend met à jour si pas déjà fait

## 📊 Modèles de données (MongoDB)

### Collections principales

#### users
```python
{
  "user_id": "user_abc123",  # Custom UUID
  "email": "user@example.com",
  "name": "Marie Dupont",
  "picture": "https://...",
  "role": "customer",  # customer | staff | admin
  "addresses": [
    {
      "address_id": "addr_xyz",
      "type": "billing",  # billing | shipping
      "first_name": "Marie",
      "last_name": "Dupont",
      "street": "12 rue de la Paix",
      "city": "Paris",
      "postal_code": "75001",
      "country": "FR",
      "phone": "+33612345678",
      "is_default": true
    }
  ],
  "wishlist": ["prod_123", "prod_456"],
  "created_at": "2025-01-15T10:00:00Z"
}
```

#### user_sessions
```python
{
  "session_id": "sess_abc",
  "user_id": "user_abc123",
  "session_token": "jwt_token_here",
  "expires_at": "2025-01-22T10:00:00Z",
  "created_at": "2025-01-15T10:00:00Z"
}
```

#### categories
```python
{
  "category_id": "cat_abc",
  "name": "Soins Visage",
  "slug": "soins-visage",
  "description": "Crèmes, sérums...",
  "image_url": "https://...",
  "parent_id": null,  # Pour catégories imbriquées
  "order": 1,
  "active": true
}
```

#### products
```python
{
  "product_id": "prod_abc",
  "name": "Sérum Éclat Vitamine C",
  "slug": "serum-eclat-vitamine-c",
  "description": "Un sérum illuminateur...",
  "short_description": "Illumine et unifie le teint",
  "price": 49.90,
  "compare_at_price": 59.90,
  "category_id": "cat_abc",
  "tags": ["bio", "vegan", "anti-âge"],
  "images": [
    "https://unsplash.com/...",
    "https://unsplash.com/..."
  ],
  "variants": [
    {
      "variant_id": "var_001",
      "name": "30ml",
      "sku": "SER-VIT-30",
      "price": 49.90,
      "stock": 125,
      "weight": 100  # grammes
    },
    {
      "variant_id": "var_002",
      "name": "50ml",
      "sku": "SER-VIT-50",
      "price": 69.90,
      "stock": 80,
      "weight": 150
    }
  ],
  "ingredients": ["Aqua", "Ascorbic Acid", "Hyaluronic Acid"],
  "usage": "Appliquer matin et soir sur peau propre...",
  "faq": [
    {
      "question": "Convient-il aux peaux sensibles ?",
      "answer": "Oui, formulé sans parfum ni alcool..."
    }
  ],
  "rating": 4.8,
  "reviews_count": 247,
  "seo_title": "Sérum Vitamine C | L'Éclat Doux",
  "seo_description": "Découvrez notre sérum...",
  "active": true,
  "featured": true,
  "created_at": "2025-01-10T10:00:00Z",
  "updated_at": "2025-01-15T10:00:00Z"
}
```

#### carts
```python
{
  "cart_id": "cart_abc",
  "user_id": "user_abc123",  # null si guest
  "session_id": "browser_session_xyz",  # Pour guests
  "items": [
    {
      "product_id": "prod_abc",
      "variant_id": "var_001",
      "quantity": 2,
      "price": 49.90  # Prix au moment de l'ajout
    }
  ],
  "promo_code": "WELCOME10",
  "discount_amount": 9.98,
  "subtotal": 99.80,
  "shipping_cost": 4.90,
  "tax_amount": 20.94,  # TVA 20%
  "total": 115.66,
  "updated_at": "2025-01-15T10:30:00Z"
}
```

#### orders
```python
{
  "order_id": "ord_abc",
  "order_number": "ORD-2025-00123",
  "user_id": "user_abc123",
  "email": "user@example.com",
  "status": "processing",  # pending | processing | shipped | delivered | cancelled
  "payment_status": "paid",  # pending | paid | failed | refunded
  "items": [
    {
      "product_id": "prod_abc",
      "variant_id": "var_001",
      "name": "Sérum Éclat Vitamine C",
      "variant_name": "30ml",
      "quantity": 2,
      "price": 49.90,
      "subtotal": 99.80,
      "image_url": "https://..."
    }
  ],
  "billing_address": { "..." },
  "shipping_address": { "..." },
  "shipping_method": {
    "name": "Colissimo Standard",
    "carrier": "colissimo",
    "price": 4.90,
    "estimated_days": "2-3"
  },
  "promo_code": "WELCOME10",
  "discount_amount": 9.98,
  "subtotal": 99.80,
  "shipping_cost": 4.90,
  "tax_amount": 20.94,
  "total": 115.66,
  "notes": "Livraison le matin si possible",
  "tracking_number": "3S123456789FR",
  "created_at": "2025-01-15T10:00:00Z",
  "updated_at": "2025-01-15T11:00:00Z"
}
```

#### payment_transactions
```python
{
  "transaction_id": "txn_abc",
  "order_id": "ord_abc",
  "user_id": "user_abc123",
  "stripe_session_id": "cs_test_abc",
  "stripe_payment_intent_id": "pi_abc",
  "amount": 115.66,
  "currency": "EUR",
  "status": "paid",  # pending | paid | failed | refunded
  "payment_method": "card",  # card | apple_pay | google_pay
  "metadata": {
    "order_number": "ORD-2025-00123",
    "user_email": "user@example.com"
  },
  "created_at": "2025-01-15T10:00:00Z",
  "updated_at": "2025-01-15T10:05:00Z"
}
```

#### promo_codes
```python
{
  "promo_id": "promo_abc",
  "code": "WELCOME10",
  "type": "percentage",  # percentage | fixed
  "value": 10,  # 10% ou 10 EUR
  "min_purchase": 50.00,
  "max_discount": 20.00,
  "usage_limit": 1000,
  "usage_count": 247,
  "user_limit": 1,  # Par utilisateur
  "active": true,
  "valid_from": "2025-01-01T00:00:00Z",
  "valid_until": "2025-12-31T23:59:59Z"
}
```

#### reviews
```python
{
  "review_id": "rev_abc",
  "product_id": "prod_abc",
  "user_id": "user_abc123",
  "rating": 5,  # 1-5
  "title": "Incroyable !",
  "comment": "Ma peau n'a jamais été aussi lumineuse...",
  "verified_purchase": true,
  "helpful_count": 12,
  "status": "approved",  # pending | approved | rejected
  "created_at": "2025-01-14T10:00:00Z"
}
```

## 📡 Routes API

### Auth (`/api/auth`)
- `POST /login` - Login email/password (retourne JWT)
- `POST /register` - Inscription
- `POST /google/callback` - Exchange session_id (Google OAuth)
- `GET /me` - Données utilisateur actuel
- `POST /logout` - Déconnexion (supprime session)
- `POST /forgot-password` - Réinitialisation mot de passe

### Products (`/api/products`)
- `GET /` - Liste produits (filters, sort, pagination)
- `GET /featured` - Produits mis en avant
- `GET /best-sellers` - Best sellers
- `GET /:id` - Détails produit
- `POST /` - Créer produit (admin)
- `PUT /:id` - Modifier produit (admin)
- `DELETE /:id` - Supprimer produit (admin)

### Categories (`/api/categories`)
- `GET /` - Liste catégories
- `GET /:id` - Détails catégorie
- `POST /` - Créer catégorie (admin)
- `PUT /:id` - Modifier catégorie (admin)
- `DELETE /:id` - Supprimer catégorie (admin)

### Cart (`/api/cart`)
- `GET /` - Récupérer panier actuel
- `POST /items` - Ajouter au panier
- `PUT /items/:productId` - Modifier quantité
- `DELETE /items/:productId` - Retirer du panier
- `POST /apply-promo` - Appliquer code promo
- `DELETE /clear` - Vider panier

### Orders (`/api/orders`)
- `GET /` - Liste commandes utilisateur
- `GET /:id` - Détails commande
- `POST /` - Créer commande (après paiement)
- `PUT /:id/cancel` - Annuler commande
- `GET /admin` - Toutes les commandes (admin)
- `PUT /admin/:id/status` - Modifier statut (admin)

### Payments (`/api/payments`)
- `POST /checkout/session` - Créer session Stripe
- `GET /checkout/status/:sessionId` - Vérifier statut paiement
- `POST /webhook/stripe` - Webhooks Stripe

### Admin (`/api/admin`)
- `GET /dashboard` - KPI dashboard
- `GET /analytics` - Statistiques détaillées
- `GET /customers` - Liste clients
- `GET /customers/:id` - Détails client

### Reviews (`/api/reviews`)
- `GET /product/:productId` - Avis d'un produit
- `POST /` - Créer avis
- `PUT /:id/helpful` - Marquer avis utile

## 🎨 Pages Frontend

### Public
1. **Accueil** (`/`) - Hero, best-sellers, routine, témoignages
2. **Catalogue** (`/boutique`) - Tous les produits avec filtres
3. **Catégorie** (`/categorie/:slug`) - Produits par catégorie
4. **Produit** (`/produit/:slug`) - Fiche produit détaillée
5. **Panier** (`/panier`) - Vue complète panier
6. **Checkout** (`/commande`) - Processus commande
7. **Confirmation** (`/commande/confirmation/:orderId`) - Confirmation commande
8. **Mentions légales** (`/mentions-legales`)
9. **CGV** (`/cgv`)
10. **Politique de confidentialité** (`/confidentialite`)

### Authentifié
11. **Compte** (`/compte`) - Dashboard client
12. **Profil** (`/compte/profil`) - Modifier profil
13. **Commandes** (`/compte/commandes`) - Historique
14. **Wishlist** (`/compte/favoris`) - Produits favoris
15. **Adresses** (`/compte/adresses`) - Gestion adresses

### Admin
16. **Admin Dashboard** (`/admin`) - Vue d'ensemble
17. **Produits** (`/admin/produits`) - Gestion produits
18. **Catégories** (`/admin/categories`) - Gestion catégories
19. **Commandes** (`/admin/commandes`) - Gestion commandes
20. **Clients** (`/admin/clients`) - Gestion clients
21. **Codes promo** (`/admin/promos`) - Gestion promotions
22. **Livraison** (`/admin/livraison`) - Config livraison
23. **Analytics** (`/admin/analytics`) - Statistiques

## 🚀 Fonctionnalités clés

### Client
✅ Navigation fluide avec glassmorphism header
✅ Recherche produits en temps réel
✅ Filtres avancés (prix, catégorie, tags, stock)
✅ Tri (populaire, prix, nouveauté, avis)
✅ Galerie produit avec zoom
✅ Variantes produit (teintes, tailles)
✅ Wishlist synchronisée
✅ Panier persistant (localStorage + backend)
✅ Codes promo
✅ Estimation livraison temps réel
✅ Checkout Stripe sécurisé
✅ Suivi commande
✅ Factures PDF
✅ Avis produits vérifiés
✅ Produits similaires
✅ Bundles produits

### Admin
✅ Dashboard KPI (CA, commandes, conversion)
✅ CRUD complet produits/catégories
✅ Gestion stock en temps réel
✅ Gestion commandes (statuts, notes)
✅ Gestion clients (segments, historique)
✅ Création codes promo avec règles
✅ Configuration zones livraison
✅ Modération avis
✅ Analytics détaillés (recharts)
✅ Export données CSV

### Emails automatiques
📧 Confirmation commande
📧 Expédition + tracking
📧 Livraison
📧 Panier abandonné (24h)
📧 Réinitialisation mot de passe
📧 Bienvenue nouveau client

## 🔒 Sécurité

- JWT tokens (7 jours)
- httpOnly cookies (sameSite=None, secure=True)
- Rate limiting sur auth endpoints
- Validation inputs (Pydantic)
- Protection CSRF
- Exclusion MongoDB _id (utilise custom user_id)
- Secrets Stripe vérifiés (webhooks)
- CORS configuré

## 📈 Performance

- Images lazy loading
- Framer Motion animations optimisées
- API responses paginées
- MongoDB indexes (email, product_id, order_number)
- Debounce recherche
- Cache catégories/produits featured
- Compression réponses API

## 🧪 Testing

- Backend: Pytest (API endpoints, auth flow)
- Frontend: Playwright (parcours achat complet)
- Stripe: Test cards, webhooks events
- Auth: Google OAuth mock + real flow

## 🌍 SEO

- Metadata dynamiques par page
- OpenGraph images produits
- Schema.org (Product, Review, Breadcrumb, Organization)
- Sitemap.xml dynamique
- URLs friendly (slugs)
- Alt text images

## 📦 Seed Data

- 4 catégories
- 20 produits complets (images Unsplash, descriptions marketing)
- 5 codes promo actifs
- 10 avis vérifiés
- 5 bundles produits
- 10 commandes fictives (statuts variés)
- 3 utilisateurs test (customer, staff, admin)

## 🚀 Déploiement

### Local
```bash
# Backend
cd /app/backend
pip install -r requirements.txt
python server.py

# Frontend
cd /app/frontend
yarn install
yarn start
```

### Production
- Backend: Supervisor (déjà configuré)
- Frontend: Build + serve static
- DB: MongoDB Atlas recommandé
- Stripe: Mode production (webhooks URL publique)
- Emails: Service SMTP production

## 📝 Variables d'environnement

### Backend (.env)
```
MONGO_URL=mongodb://localhost:27017
DB_NAME=eleganz_db
CORS_ORIGINS=*
JWT_SECRET=your_jwt_secret_here
STRIPE_API_KEY=sk_test_emergent
GOOGLE_OAUTH_CLIENT_ID=from_emergent_playbook
```

### Frontend (.env)
```
REACT_APP_BACKEND_URL=https://eleganz.preview.emergentagent.com
REACT_APP_STRIPE_PUBLIC_KEY=pk_test_emergent
```

## 🎯 Prochaines étapes (V2)

- [ ] Multi-langue (FR/EN)
- [ ] Programme fidélité (points)
- [ ] Abonnements produits récurrents
- [ ] Chat support live
- [ ] Comparateur produits
- [ ] Blog beauté
- [ ] Marketplace (multi-vendeurs)
- [ ] App mobile (React Native)
- [ ] AR "Essayage virtuel"
- [ ] Recommandations IA personnalisées
