import React, { useState, useEffect } from 'react';
import { Link, useParams } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Star } from 'lucide-react';
import api from '../utils/api';

const Catalog = () => {
  const { slug } = useParams();
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [categories, setCategories] = useState([]);

  useEffect(() => {
    fetchCategories();
  }, []);

  useEffect(() => {
    fetchProducts();
  }, [slug]);

  const fetchCategories = async () => {
    try {
      const response = await api.get('/api/categories');
      setCategories(response.data);
    } catch (error) {
      console.error('Fetch categories error:', error);
    }
  };

  const fetchProducts = async () => {
    setLoading(true);
    try {
      const params = {};
      if (slug) {
        const category = categories.find(c => c.slug === slug);
        if (category) {
          params.category_id = category.category_id;
        }
      }
      const response = await api.get('/api/products', { params });
      setProducts(response.data);
    } catch (error) {
      console.error('Fetch products error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-neutral-50">
      {/* Header */}
      <div className="bg-white border-b border-neutral-200">
        <div className="container-elegant py-12">
          <h1 className="text-4xl md:text-5xl mb-4" style={{ fontFamily: 'Playfair Display, serif' }} data-testid="catalog-title">
            {slug ? categories.find(c => c.slug === slug)?.name : 'Tous les produits'}
          </h1>
          <p className="text-charcoal/70">
            {products.length} produit{products.length > 1 ? 's' : ''}
          </p>
        </div>
      </div>

      {/* Filters & Products */}
      <div className="container-elegant py-12">
        <div className="flex flex-col lg:flex-row gap-8">
          {/* Sidebar Filters */}
          <aside className="w-full lg:w-64 flex-shrink-0">
            <div className="bg-white rounded-2xl p-6 sticky top-24">
              <h3 className="text-lg font-semibold mb-4" style={{ fontFamily: 'Playfair Display, serif' }}>
                Catégories
              </h3>
              <ul className="space-y-3">
                <li>
                  <Link
                    to="/boutique"
                    className={`block text-sm ${!slug ? 'text-gold font-semibold' : 'text-charcoal/70 hover:text-gold'} transition-colors`}
                  >
                    Tous les produits
                  </Link>
                </li>
                {categories.map((category) => (
                  <li key={category.category_id}>
                    <Link
                      to={`/categorie/${category.slug}`}
                      className={`block text-sm ${slug === category.slug ? 'text-gold font-semibold' : 'text-charcoal/70 hover:text-gold'} transition-colors`}
                    >
                      {category.name}
                    </Link>
                  </li>
                ))}
              </ul>
            </div>
          </aside>

          {/* Products Grid */}
          <div className="flex-1">
            {loading ? (
              <div className="product-grid">
                {[...Array(8)].map((_, i) => (
                  <div key={i} className="skeleton h-96 rounded-2xl" />
                ))}
              </div>
            ) : products.length === 0 ? (
              <div className="empty-state">
                <p className="text-xl text-charcoal/60">Aucun produit trouvé</p>
              </div>
            ) : (
              <div className="product-grid">
                {products.map((product, index) => (
                  <motion.div
                    key={product.product_id}
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.5, delay: index * 0.05 }}
                  >
                    <Link to={`/produit/${product.slug}`} className="product-card block" data-testid={`product-${product.slug}`}>
                      <div className="aspect-product overflow-hidden rounded-t-2xl relative">
                        {product.compare_at_price && (
                          <div className="absolute top-3 right-3 z-10">
                            <span className="badge badge-error">
                              -{Math.round(((product.compare_at_price - product.price) / product.compare_at_price) * 100)}%
                            </span>
                          </div>
                        )}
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
          </div>
        </div>
      </div>
    </div>
  );
};

export default Catalog;
