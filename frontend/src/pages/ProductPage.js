import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Star, Heart, ShoppingBag, Check } from 'lucide-react';
import { toast } from 'sonner';
import api from '../utils/api';
import { useCart } from '../hooks/useCart';
import { useAuth } from '../hooks/useAuth';

const ProductPage = () => {
  const { slug } = useParams();
  const { addToCart } = useCart();
  const { user } = useAuth();
  const [product, setProduct] = useState(null);
  const [selectedVariant, setSelectedVariant] = useState(null);
  const [quantity, setQuantity] = useState(1);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProduct();
  }, [slug]);

  const fetchProduct = async () => {
    try {
      const response = await api.get(`/api/products/slug/${slug}`);
      setProduct(response.data);
      if (response.data.variants.length > 0) {
        setSelectedVariant(response.data.variants[0]);
      }
    } catch (error) {
      console.error('Fetch product error:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAddToCart = async () => {
    if (!selectedVariant) {
      toast.error('Veuillez sélectionner une variante');
      return;
    }
    try {
      await addToCart(product.product_id, selectedVariant.variant_id, quantity);
    } catch (error) {
      // Error handled in useCart
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-gold"></div>
      </div>
    );
  }

  if (!product) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-xl text-charcoal/60">Produit non trouvé</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-white">
      <div className="container-elegant py-12">
        {/* Breadcrumb */}
        <div className="mb-8 flex items-center space-x-2 text-sm text-charcoal/60">
          <Link to="/" className="hover:text-gold">Accueil</Link>
          <span>/</span>
          <Link to="/boutique" className="hover:text-gold">Boutique</Link>
          <span>/</span>
          <span className="text-charcoal">{product.name}</span>
        </div>

        {/* Product Content */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
          {/* Gallery */}
          <div className="space-y-4" data-testid="product-gallery">
            <div className="aspect-square rounded-2xl overflow-hidden">
              <img
                src={product.images[0]}
                alt={product.name}
                className="w-full h-full object-cover"
              />
            </div>
            {product.images.length > 1 && (
              <div className="grid grid-cols-4 gap-4">
                {product.images.slice(1, 5).map((image, idx) => (
                  <div key={idx} className="aspect-square rounded-xl overflow-hidden cursor-pointer hover:opacity-75 transition-opacity">
                    <img src={image} alt={`${product.name} ${idx + 2}`} className="w-full h-full object-cover" />
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* Details */}
          <div>
            <div className="mb-6">
              {product.tags.length > 0 && (
                <div className="flex flex-wrap gap-2 mb-4">
                  {product.tags.map((tag) => (
                    <span key={tag} className="badge badge-pink">
                      {tag}
                    </span>
                  ))}
                </div>
              )}
              <h1 className="text-4xl mb-4" style={{ fontFamily: 'Playfair Display, serif' }} data-testid="product-name">
                {product.name}
              </h1>
              <p className="text-xl text-charcoal/70 mb-6">
                {product.short_description}
              </p>
              <div className="flex items-baseline space-x-4 mb-6">
                <span className="text-3xl font-bold text-charcoal" data-testid="product-price">
                  {selectedVariant?.price.toFixed(2) || product.price.toFixed(2)}€
                </span>
                {product.compare_at_price && (
                  <span className="text-xl text-charcoal/50 line-through">
                    {product.compare_at_price.toFixed(2)}€
                  </span>
                )}
              </div>
              {product.rating > 0 && (
                <div className="flex items-center space-x-2 mb-6">
                  <div className="flex">
                    {[...Array(5)].map((_, i) => (
                      <Star
                        key={i}
                        className={`h-5 w-5 ${i < Math.floor(product.rating) ? 'text-gold fill-gold' : 'text-gray-300'}`}
                      />
                    ))}
                  </div>
                  <span className="text-sm text-charcoal/70">
                    {product.rating} ({product.reviews_count} avis)
                  </span>
                </div>
              )}
            </div>

            {/* Variants */}
            {product.variants.length > 1 && (
              <div className="mb-6">
                <label className="block text-sm font-semibold mb-3">Taille</label>
                <div className="flex flex-wrap gap-3">
                  {product.variants.map((variant) => (
                    <button
                      key={variant.variant_id}
                      onClick={() => setSelectedVariant(variant)}
                      className={`px-6 py-3 rounded-full border-2 transition-all ${
                        selectedVariant?.variant_id === variant.variant_id
                          ? 'border-gold bg-gold text-white'
                          : 'border-neutral-200 hover:border-gold'
                      }`}
                      data-testid={`variant-${variant.name}`}
                    >
                      {variant.name}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Quantity & Actions */}
            <div className="space-y-4 mb-8">
              <div>
                <label className="block text-sm font-semibold mb-3">Quantité</label>
                <div className="flex items-center space-x-4">
                  <button
                    onClick={() => setQuantity(Math.max(1, quantity - 1))}
                    className="quantity-btn"
                    data-testid="decrease-quantity"
                  >
                    -
                  </button>
                  <span className="text-lg font-semibold w-12 text-center" data-testid="quantity-display">{quantity}</span>
                  <button
                    onClick={() => setQuantity(quantity + 1)}
                    className="quantity-btn"
                    data-testid="increase-quantity"
                  >
                    +
                  </button>
                </div>
              </div>

              <div className="flex gap-4">
                <button
                  onClick={handleAddToCart}
                  className="flex-1 btn-primary inline-flex items-center justify-center space-x-2"
                  data-testid="add-to-cart-button"
                >
                  <ShoppingBag className="h-5 w-5" />
                  <span>Ajouter au panier</span>
                </button>
                {user && (
                  <button
                    className="w-14 h-14 rounded-full border-2 border-neutral-200 hover:border-gold flex items-center justify-center transition-colors"
                    data-testid="wishlist-button"
                  >
                    <Heart className="h-5 w-5" />
                  </button>
                )}
              </div>
            </div>

            {/* Benefits */}
            <div className="bg-primary-pink rounded-2xl p-6 space-y-3">
              <div className="flex items-center space-x-3">
                <Check className="h-5 w-5 text-gold" />
                <span className="text-sm">Livraison gratuite dès 50€</span>
              </div>
              <div className="flex items-center space-x-3">
                <Check className="h-5 w-5 text-gold" />
                <span className="text-sm">Paiement sécurisé</span>
              </div>
              <div className="flex items-center space-x-3">
                <Check className="h-5 w-5 text-gold" />
                <span className="text-sm">Retour gratuit sous 30 jours</span>
              </div>
            </div>
          </div>
        </div>

        {/* Description */}
        <div className="mt-16">
          <h2 className="text-3xl mb-6" style={{ fontFamily: 'Playfair Display, serif' }}>
            Description
          </h2>
          <p className="text-charcoal/80 leading-relaxed mb-8">
            {product.description}
          </p>

          {product.ingredients.length > 0 && (
            <div className="mb-8">
              <h3 className="text-xl font-semibold mb-4">Ingrédients</h3>
              <p className="text-sm text-charcoal/70">
                {product.ingredients.join(', ')}
              </p>
            </div>
          )}

          {product.usage && (
            <div className="mb-8">
              <h3 className="text-xl font-semibold mb-4">Utilisation</h3>
              <p className="text-charcoal/80 leading-relaxed">
                {product.usage}
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default ProductPage;
