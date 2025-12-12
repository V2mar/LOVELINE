from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional, Dict, Any
from datetime import datetime

class Address(BaseModel):
    address_id: str
    type: str  # billing | shipping
    first_name: str
    last_name: str
    street: str
    city: str
    postal_code: str
    country: str
    phone: str
    is_default: bool = False

class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    user_id: str
    email: str
    name: str
    picture: Optional[str] = None
    role: str = "customer"  # customer | staff | admin
    addresses: List[Address] = []
    wishlist: List[str] = []
    created_at: datetime

class UserSession(BaseModel):
    model_config = ConfigDict(extra="ignore")
    session_id: str
    user_id: str
    session_token: str
    expires_at: datetime
    created_at: datetime

class Category(BaseModel):
    model_config = ConfigDict(extra="ignore")
    category_id: str
    name: str
    slug: str
    description: str
    image_url: str
    parent_id: Optional[str] = None
    order: int = 0
    active: bool = True

class ProductVariant(BaseModel):
    variant_id: str
    name: str
    sku: str
    price: float
    stock: int
    weight: int  # grammes

class FAQ(BaseModel):
    question: str
    answer: str

class Product(BaseModel):
    model_config = ConfigDict(extra="ignore")
    product_id: str
    name: str
    slug: str
    description: str
    short_description: str
    price: float
    compare_at_price: Optional[float] = None
    category_id: str
    tags: List[str] = []
    images: List[str] = []
    variants: List[ProductVariant] = []
    ingredients: List[str] = []
    usage: str = ""
    faq: List[FAQ] = []
    rating: float = 0.0
    reviews_count: int = 0
    seo_title: str = ""
    seo_description: str = ""
    active: bool = True
    featured: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class CartItem(BaseModel):
    product_id: str
    variant_id: str
    quantity: int
    price: float

class Cart(BaseModel):
    model_config = ConfigDict(extra="ignore")
    cart_id: str
    user_id: Optional[str] = None
    session_id: Optional[str] = None
    items: List[CartItem] = []
    promo_code: Optional[str] = None
    discount_amount: float = 0.0
    subtotal: float = 0.0
    shipping_cost: float = 0.0
    tax_amount: float = 0.0
    total: float = 0.0
    updated_at: datetime

class ShippingMethod(BaseModel):
    name: str
    carrier: str
    price: float
    estimated_days: str

class OrderItem(BaseModel):
    product_id: str
    variant_id: str
    name: str
    variant_name: str
    quantity: int
    price: float
    subtotal: float
    image_url: str

class Order(BaseModel):
    model_config = ConfigDict(extra="ignore")
    order_id: str
    order_number: str
    user_id: str
    email: str
    status: str  # pending | processing | shipped | delivered | cancelled
    payment_status: str  # pending | paid | failed | refunded
    items: List[OrderItem]
    billing_address: Dict[str, Any]
    shipping_address: Dict[str, Any]
    shipping_method: ShippingMethod
    promo_code: Optional[str] = None
    discount_amount: float = 0.0
    subtotal: float = 0.0
    shipping_cost: float = 0.0
    tax_amount: float = 0.0
    total: float
    notes: Optional[str] = None
    tracking_number: Optional[str] = None
    created_at: datetime
    updated_at: datetime

class PaymentTransaction(BaseModel):
    model_config = ConfigDict(extra="ignore")
    transaction_id: str
    order_id: Optional[str] = None
    user_id: Optional[str] = None
    stripe_session_id: str
    stripe_payment_intent_id: Optional[str] = None
    amount: float
    currency: str = "eur"
    status: str  # pending | paid | failed | refunded
    payment_method: Optional[str] = None
    metadata: Dict[str, Any] = {}
    created_at: datetime
    updated_at: datetime

class PromoCode(BaseModel):
    model_config = ConfigDict(extra="ignore")
    promo_id: str
    code: str
    type: str  # percentage | fixed
    value: float
    min_purchase: float = 0.0
    max_discount: Optional[float] = None
    usage_limit: int
    usage_count: int = 0
    user_limit: int = 1
    active: bool = True
    description: str = ""
    valid_from: datetime
    valid_until: datetime

class Review(BaseModel):
    model_config = ConfigDict(extra="ignore")
    review_id: str
    product_id: str
    user_id: str
    user_name: str
    rating: int  # 1-5
    title: str
    comment: str
    verified_purchase: bool = False
    helpful_count: int = 0
    status: str = "pending"  # pending | approved | rejected
    created_at: datetime

class LoginRequest(BaseModel):
    email: str
    password: str

class RegisterRequest(BaseModel):
    email: str
    name: str
    password: str

class GoogleOAuthRequest(BaseModel):
    session_id: str

class AddToCartRequest(BaseModel):
    product_id: str
    variant_id: str
    quantity: int = 1

class UpdateCartItemRequest(BaseModel):
    quantity: int

class ApplyPromoRequest(BaseModel):
    promo_code: str

class CheckoutRequest(BaseModel):
    billing_address: Dict[str, Any]
    shipping_address: Dict[str, Any]
    shipping_method: str
    notes: Optional[str] = None
