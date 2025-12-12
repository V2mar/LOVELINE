import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { ArrowRight, Sparkles, Heart, Star } from 'lucide-react';
import api from '../utils/api';

const Home = () => {
  const [featuredProducts, setFeaturedProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchFeaturedProducts();
  }, []);

  const fetchFeaturedProducts = async () => {
    try {
      const response = await api.get('/api/products/featured');
      setFeaturedProducts(response.data);
    } catch (error) {
      console.error('Fetch featured products error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      {/* Hero Section */}
      <section className="relative h-[80vh] flex items-center justify-center overflow-hidden" data-testid="hero-section">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{
            backgroundImage: 'url("https://images.unsplash.com/photo-1764585966150-13611b2fee39?w=1600")',
          }}
        >
          <div className="absolute inset-0 bg-gradient-to-b from-transparent via-transparent to-primary-pink/80" />
        </div>
        
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          className="relative z-10 text-center px-6 max-w-4xl mx-auto"
        >
          <h1 className="text-5xl md:text-7xl mb-6 text-white" style={{ fontFamily: 'Playfair Display, serif' }}>
            L'Éclat qui sommeille en vous
          </h1>
          <p className="text-lg md:text-xl text-white/90 mb-12 max-w-2xl mx-auto leading-relaxed">
            Découvrez nos cosmétiques bio & vegan pour révéler la beauté naturelle de votre peau.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link
              to="/boutique"
              className="btn-primary inline-flex items-center justify-center space-x-2"
              data-testid="shop-now-button"
            >
              <span>Découvrir la boutique</span>
              <ArrowRight className="h-4 w-4" />
            </Link>
          </div>
        </motion.div>
      </section>

      {/* Featured Products */}
      <section className="section-spacing bg-white" data-testid="featured-products-section">
        <div className="container-elegant">
          <div className="text-center mb-16">
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.6 }}
            >
              <h2 className="text-4xl md:text-5xl mb-6" style={{ fontFamily: 'Playfair Display, serif' }}>
                Nos Coups de Cœur
              </h2>
              <p className="text-lg text-charcoal/70 max-w-2xl mx-auto">
                Sélection des produits les plus aimés par notre communauté
              </p>
            </motion.div>
          </div>

          {loading ? (
            <div className="product-grid">
              {[...Array(4)].map((_, i) => (
                <div key={i} className="skeleton h-96 rounded-2xl" />
              ))}
            </div>
          ) : (
            <div className="product-grid">
              {featuredProducts.map((product, index) => (
                <motion.div
                  key={product.product_id}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ duration: 0.5, delay: index * 0.1 }}
                >
                  <Link to={`/produit/${product.slug}`} className="product-card block" data-testid={`product-card-${product.slug}`}>
                    <div className="aspect-product overflow-hidden rounded-t-2xl">
                      <img
                        src={product.images[0]}
                        alt={product.name}
                        className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                      />
                    </div>
                    <div className="p-6">
                      {product.tags.length > 0 && (
                        <div className="flex flex-wrap gap-2 mb-3">
                          {product.tags.slice(0, 2).map((tag) => (
                            <span key={tag} className="badge badge-pink text-xs">
                              {tag}
                            </span>
                          ))}
                        </div>
                      )}
                      <h3 className="text-lg font-semibold mb-2" style={{ fontFamily: 'Playfair Display, serif' }}>
                        {product.name}
                      </h3>
                      <p className="text-sm text-charcoal/70 mb-4 line-clamp-2">
                        {product.short_description}
                      </p>
                      <div className="flex items-center justify-between">
                        <div>
                          <span className="price-display">{product.price.toFixed(2)}€</span>
                          {product.compare_at_price && (
                            <span className="price-compare ml-2">{product.compare_at_price.toFixed(2)}€</span>
                          )}
                        </div>
                        {product.rating > 0 && (
                          <div className="flex items-center space-x-1">
                            <Star className="h-4 w-4 text-gold fill-gold" />
                            <span className="text-sm text-charcoal">{product.rating}</span>
                          </div>
                        )}
                      </div>
                    </div>
                  </Link>
                </motion.div>
              ))}
            </div>
          )}

          <div className="text-center mt-12">
            <Link to="/boutique" className="btn-secondary" data-testid="view-all-products">
              Voir tous les produits
            </Link>
          </div>
        </div>
      </section>

      {/* Benefits */}
      <section className="section-spacing bg-primary-pink" data-testid="benefits-section">
        <div className="container-elegant">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-12">
            {[
              {
                icon: <Sparkles className="h-8 w-8" />,
                title: '100% Naturel',
                description: 'Formules bio et vegan sans ingrédients controversés'
              },
              {
                icon: <Heart className="h-8 w-8" />,
                title: 'Fabriqué avec amour',
                description: 'Production artisanale en France avec passion'
              },
              {
                icon: <Star className="h-8 w-8" />,
                title: 'Résultats prouvés',
                description: 'Testé dermatologiquement et approuvé par notre communauté'
              }
            ].map((benefit, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.5, delay: index * 0.1 }}
                className="feature-card text-center"
              >
                <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-white text-gold mb-6">
                  {benefit.icon}
                </div>
                <h3 className="text-xl font-semibold mb-3" style={{ fontFamily: 'Playfair Display, serif' }}>
                  {benefit.title}
                </h3>
                <p className="text-charcoal/70">
                  {benefit.description}
                </p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
