import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Trash2, Plus, Minus, ShoppingBag } from 'lucide-react';
import { useCart } from '../hooks/useCart';

const Cart = () => {
  const navigate = useNavigate();
  const { cart, updateQuantity, removeItem, loading } = useCart();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-gold"></div>
      </div>
    );
  }

  if (!cart.items || cart.items.length === 0) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-neutral-50">
        <div className="empty-state">
          <ShoppingBag className="h-24 w-24 text-neutral-300 mb-6 mx-auto" />
          <h2 className="text-3xl mb-4" style={{ fontFamily: 'Playfair Display, serif' }}>
            Votre panier est vide
          </h2>
          <p className="text-charcoal/60 mb-8">
            Découvrez nos produits et commencez votre routine beauté
          </p>
          <Link to="/boutique" className="btn-primary" data-testid="shop-now">
            Découvrir la boutique
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-neutral-50">
      <div className="container-elegant py-12">
        <h1 className="text-4xl mb-12" style={{ fontFamily: 'Playfair Display, serif' }} data-testid="cart-title">
          Mon Panier
        </h1>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Cart Items */}
          <div className="lg:col-span-2 space-y-6">
            {cart.items.map((item) => (
              <div key={`${item.product_id}-${item.variant_id}`} className="bg-white rounded-2xl p-6 flex gap-6" data-testid={`cart-item-${item.product_id}`}>
                <div className="w-24 h-24 rounded-xl overflow-hidden flex-shrink-0">
                  <div className="w-full h-full bg-neutral-200" />
                </div>
                <div className="flex-1">
                  <h3 className="font-semibold mb-2">Produit ID: {item.product_id}</h3>
                  <p className="text-sm text-charcoal/60 mb-4">Variante: {item.variant_id}</p>
                  <div className="flex items-center space-x-4">
                    <button
                      onClick={() => updateQuantity(item.product_id, item.variant_id, item.quantity - 1)}
                      className="quantity-btn"
                      disabled={item.quantity <= 1}
                      data-testid={`decrease-${item.product_id}`}
                    >
                      <Minus className="h-4 w-4" />
                    </button>
                    <span className="w-8 text-center font-semibold" data-testid={`quantity-${item.product_id}`}>
                      {item.quantity}
                    </span>
                    <button
                      onClick={() => updateQuantity(item.product_id, item.variant_id, item.quantity + 1)}
                      className="quantity-btn"
                      data-testid={`increase-${item.product_id}`}
                    >
                      <Plus className="h-4 w-4" />
                    </button>
                  </div>
                </div>
                <div className="flex flex-col items-end justify-between">
                  <button
                    onClick={() => removeItem(item.product_id, item.variant_id)}
                    className="text-charcoal/60 hover:text-red-500 transition-colors"
                    data-testid={`remove-${item.product_id}`}
                  >
                    <Trash2 className="h-5 w-5" />
                  </button>
                  <span className="font-bold text-lg" data-testid={`price-${item.product_id}`}>
                    {(item.price * item.quantity).toFixed(2)}€
                  </span>
                </div>
              </div>
            ))}
          </div>

          {/* Summary */}
          <div className="lg:col-span-1">
            <div className="bg-white rounded-2xl p-6 sticky top-24">
              <h2 className="text-2xl mb-6" style={{ fontFamily: 'Playfair Display, serif' }}>
                Récapitulatif
              </h2>
              <div className="space-y-4 mb-6">
                <div className="flex justify-between">
                  <span className="text-charcoal/70">Sous-total</span>
                  <span className="font-semibold" data-testid="subtotal">{cart.subtotal?.toFixed(2)}€</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-charcoal/70">Livraison</span>
                  <span className="font-semibold" data-testid="shipping">
                    {cart.shipping_cost === 0 ? 'Gratuite' : `${cart.shipping_cost?.toFixed(2)}€`}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-charcoal/70">TVA (20%)</span>
                  <span className="font-semibold" data-testid="tax">{cart.tax_amount?.toFixed(2)}€</span>
                </div>
                {cart.discount_amount > 0 && (
                  <div className="flex justify-between text-green-600">
                    <span>Remise</span>
                    <span className="font-semibold" data-testid="discount">-{cart.discount_amount?.toFixed(2)}€</span>
                  </div>
                )}
                <div className="border-t border-neutral-200 pt-4 flex justify-between text-xl font-bold">
                  <span>Total</span>
                  <span data-testid="total">{cart.total?.toFixed(2)}€</span>
                </div>
              </div>
              {cart.shipping_cost > 0 && (
                <div className="mb-6 p-4 bg-primary-pink rounded-xl text-sm">
                  <p className="text-charcoal/70">
                    Plus que <span className="font-bold text-gold">{(50 - cart.subtotal).toFixed(2)}€</span> pour la livraison gratuite !
                  </p>
                </div>
              )}
              <button
                onClick={() => navigate('/commande')}
                className="w-full btn-primary"
                data-testid="checkout-button"
              >
                Passer la commande
              </button>
              <Link
                to="/boutique"
                className="block text-center mt-4 text-sm text-charcoal/70 hover:text-gold transition-colors"
              >
                Continuer mes achats
              </Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Cart;
