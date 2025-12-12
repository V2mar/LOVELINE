import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Lock } from 'lucide-react';
import { useCart } from '../hooks/useCart';
import { useAuth } from '../hooks/useAuth';
import api from '../utils/api';
import { toast } from 'sonner';

const Checkout = () => {
  const navigate = useNavigate();
  const { cart } = useCart();
  const { user, loginWithGoogle } = useAuth();
  const [processing, setProcessing] = useState(false);

  const handleCheckout = async (e) => {
    e.preventDefault();
    setProcessing(true);
    
    try {
      const response = await api.post('/api/payments/checkout/session', {
        host_url: window.location.origin,
        email: user?.email || ''
      });
      
      // Rediriger vers Stripe
      window.location.href = response.data.url;
    } catch (error) {
      console.error('Checkout error:', error);
      toast.error('Erreur lors de la création de la session de paiement');
      setProcessing(false);
    }
  };

  if (!cart.items || cart.items.length === 0) {
    navigate('/panier');
    return null;
  }

  if (!user) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-neutral-50">
        <div className="bg-white rounded-2xl p-12 max-w-md w-full text-center">
          <h2 className="text-3xl mb-6" style={{ fontFamily: 'Playfair Display, serif' }}>
            Connexion requise
          </h2>
          <p className="text-charcoal/70 mb-8">
            Veuillez vous connecter pour finaliser votre commande
          </p>
          <button
            onClick={loginWithGoogle}
            className="btn-primary w-full"
            data-testid="login-to-checkout"
          >
            Se connecter avec Google
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-neutral-50">
      <div className="container-elegant py-12">
        <h1 className="text-4xl mb-12" style={{ fontFamily: 'Playfair Display, serif' }} data-testid="checkout-title">
          Finaliser la commande
        </h1>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Checkout Form */}
          <div className="lg:col-span-2">
            <form onSubmit={handleCheckout} className="space-y-6">
              <div className="bg-white rounded-2xl p-6">
                <h2 className="text-xl font-semibold mb-6">Informations de livraison</h2>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium mb-2">Email</label>
                    <input
                      type="email"
                      value={user.email}
                      disabled
                      className="w-full px-4 py-3 rounded-xl border border-neutral-200 bg-neutral-50"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium mb-2">Nom complet</label>
                    <input
                      type="text"
                      value={user.name}
                      disabled
                      className="w-full px-4 py-3 rounded-xl border border-neutral-200 bg-neutral-50"
                    />
                  </div>
                </div>
              </div>

              <button
                type="submit"
                disabled={processing}
                className="w-full btn-primary flex items-center justify-center space-x-2"
                data-testid="proceed-to-payment"
              >
                {processing ? (
                  <>
                    <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white" />
                    <span>Redirection vers le paiement...</span>
                  </>
                ) : (
                  <>
                    <Lock className="h-5 w-5" />
                    <span>Procéder au paiement</span>
                  </>
                )}
              </button>
            </form>
          </div>

          {/* Order Summary */}
          <div className="lg:col-span-1">
            <div className="bg-white rounded-2xl p-6 sticky top-24">
              <h2 className="text-xl font-semibold mb-6">Récapitulatif</h2>
              <div className="space-y-4 mb-6">
                {cart.items.map((item) => (
                  <div key={`${item.product_id}-${item.variant_id}`} className="flex justify-between text-sm">
                    <span className="text-charcoal/70">{item.quantity}x Produit</span>
                    <span className="font-semibold">{(item.price * item.quantity).toFixed(2)}€</span>
                  </div>
                ))}
                <div className="border-t border-neutral-200 pt-4 space-y-2">
                  <div className="flex justify-between text-sm">
                    <span className="text-charcoal/70">Sous-total</span>
                    <span className="font-semibold">{cart.subtotal?.toFixed(2)}€</span>
                  </div>
                  <div className="flex justify-between text-sm">
                    <span className="text-charcoal/70">Livraison</span>
                    <span className="font-semibold">
                      {cart.shipping_cost === 0 ? 'Gratuite' : `${cart.shipping_cost?.toFixed(2)}€`}
                    </span>
                  </div>
                  <div className="flex justify-between text-sm">
                    <span className="text-charcoal/70">TVA</span>
                    <span className="font-semibold">{cart.tax_amount?.toFixed(2)}€</span>
                  </div>
                </div>
                <div className="border-t border-neutral-200 pt-4 flex justify-between text-xl font-bold">
                  <span>Total</span>
                  <span data-testid="checkout-total">{cart.total?.toFixed(2)}€</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Checkout;
