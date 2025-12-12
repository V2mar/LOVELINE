import { useState, useEffect, createContext, useContext } from 'react';
import api from '../utils/api';
import { toast } from 'sonner';

const CartContext = createContext();

export const CartProvider = ({ children }) => {
  const [cart, setCart] = useState({ items: [], total: 0 });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Générer ou récupérer session_id pour guests
    if (!localStorage.getItem('guest_session_id')) {
      localStorage.setItem('guest_session_id', `guest_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`);
    }
    fetchCart();
  }, []);

  const fetchCart = async () => {
    try {
      const response = await api.get('/api/cart');
      setCart(response.data);
    } catch (error) {
      console.error('Fetch cart error:', error);
    } finally {
      setLoading(false);
    }
  };

  const addToCart = async (productId, variantId, quantity = 1) => {
    try {
      const response = await api.post('/api/cart/items', {
        product_id: productId,
        variant_id: variantId,
        quantity
      });
      setCart(response.data);
      toast.success('Produit ajouté au panier');
      return response.data;
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Erreur lors de l\'ajout au panier');
      throw error;
    }
  };

  const updateQuantity = async (productId, variantId, quantity) => {
    try {
      const response = await api.put(`/api/cart/items/${productId}/${variantId}`, { quantity });
      setCart(response.data);
      return response.data;
    } catch (error) {
      toast.error('Erreur lors de la mise à jour');
      throw error;
    }
  };

  const removeItem = async (productId, variantId) => {
    try {
      const response = await api.delete(`/api/cart/items/${productId}/${variantId}`);
      setCart(response.data);
      toast.success('Produit retiré du panier');
      return response.data;
    } catch (error) {
      toast.error('Erreur lors de la suppression');
      throw error;
    }
  };

  const applyPromoCode = async (code) => {
    try {
      const response = await api.post('/api/cart/apply-promo', { promo_code: code });
      setCart(response.data);
      toast.success('Code promo appliqué');
      return response.data;
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Code promo invalide');
      throw error;
    }
  };

  const cartCount = cart.items?.reduce((sum, item) => sum + item.quantity, 0) || 0;

  return (
    <CartContext.Provider value={{
      cart,
      cartCount,
      loading,
      addToCart,
      updateQuantity,
      removeItem,
      applyPromoCode,
      refreshCart: fetchCart
    }}>
      {children}
    </CartContext.Provider>
  );
};

export const useCart = () => {
  const context = useContext(CartContext);
  if (!context) {
    throw new Error('useCart must be used within CartProvider');
  }
  return context;
};
