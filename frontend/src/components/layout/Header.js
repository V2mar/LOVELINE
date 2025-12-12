import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { ShoppingBag, User, Heart, Menu, X, Search } from 'lucide-react';
import { useAuth } from '../../hooks/useAuth';
import { useCart } from '../../hooks/useCart';

const Header = () => {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const { user, loginWithGoogle, logout } = useAuth();
  const { cartCount } = useCart();

  const navigation = [
    { name: 'Boutique', href: '/boutique' },
    { name: 'Cils & Regard', href: '/categorie/cils-regard' },
    { name: 'Masques', href: '/categorie/masques-gommages' },
    { name: 'Soins Visage', href: '/categorie/soins-visage' },
    { name: 'Accessoires', href: '/categorie/accessoires' },
  ];

  return (
    <header className="glass-header sticky-header">
      <div className="container-elegant">
        <div className="flex items-center justify-between py-6">
          {/* Logo */}
          <Link to="/" className="flex items-center space-x-2">
            <div className="text-2xl font-bold" style={{ fontFamily: 'Playfair Display, serif' }}>
              L'Éclat Doux
            </div>
          </Link>

          {/* Desktop Navigation */}
          <nav className="hidden lg:flex items-center space-x-8">
            {navigation.map((item) => (
              <Link
                key={item.name}
                to={item.href}
                className="text-sm uppercase tracking-widest text-charcoal hover:text-gold transition-colors"
                data-testid={`nav-link-${item.name.toLowerCase().replace(/ /g, '-')}`}
              >
                {item.name}
              </Link>
            ))}
          </nav>

          {/* Right Actions */}
          <div className="flex items-center space-x-6">
            {/* Search Icon */}
            <button
              className="hidden md:block text-charcoal hover:text-gold transition-colors"
              data-testid="search-button"
            >
              <Search className="h-5 w-5" />
            </button>

            {/* Wishlist */}
            {user && (
              <Link
                to="/compte/favoris"
                className="text-charcoal hover:text-gold transition-colors"
                data-testid="wishlist-button"
              >
                <Heart className="h-5 w-5" />
              </Link>
            )}

            {/* User Menu */}
            {user ? (
              <div className="relative group">
                <button
                  className="flex items-center space-x-2 text-charcoal hover:text-gold transition-colors"
                  data-testid="user-menu-button"
                >
                  <User className="h-5 w-5" />
                  <span className="hidden md:block text-sm">{user.name.split(' ')[0]}</span>
                </button>
                <div className="absolute right-0 mt-2 w-48 bg-white rounded-2xl shadow-hover py-2 opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all z-50">
                  <Link to="/compte" className="block px-4 py-2 text-sm hover:bg-primary-pink transition-colors" data-testid="account-link">
                    Mon Compte
                  </Link>
                  <Link to="/compte/commandes" className="block px-4 py-2 text-sm hover:bg-primary-pink transition-colors" data-testid="orders-link">
                    Mes Commandes
                  </Link>
                  <button
                    onClick={logout}
                    className="block w-full text-left px-4 py-2 text-sm hover:bg-primary-pink transition-colors"
                    data-testid="logout-button"
                  >
                    Déconnexion
                  </button>
                </div>
              </div>
            ) : (
              <button
                onClick={loginWithGoogle}
                className="text-sm uppercase tracking-widest text-charcoal hover:text-gold transition-colors"
                data-testid="login-button"
              >
                Connexion
              </button>
            )}

            {/* Cart */}
            <Link
              to="/panier"
              className="relative text-charcoal hover:text-gold transition-colors"
              data-testid="cart-button"
            >
              <ShoppingBag className="h-5 w-5" />
              {cartCount > 0 && (
                <span className="absolute -top-2 -right-2 bg-gold text-white text-xs rounded-full h-5 w-5 flex items-center justify-center" data-testid="cart-count">
                  {cartCount}
                </span>
              )}
            </Link>

            {/* Mobile Menu Toggle */}
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="lg:hidden text-charcoal"
              data-testid="mobile-menu-toggle"
            >
              {mobileMenuOpen ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
            </button>
          </div>
        </div>

        {/* Mobile Menu */}
        {mobileMenuOpen && (
          <div className="lg:hidden py-6 border-t border-neutral-200" data-testid="mobile-menu">
            <nav className="flex flex-col space-y-4">
              {navigation.map((item) => (
                <Link
                  key={item.name}
                  to={item.href}
                  className="text-sm uppercase tracking-widest text-charcoal hover:text-gold transition-colors"
                  onClick={() => setMobileMenuOpen(false)}
                >
                  {item.name}
                </Link>
              ))}
            </nav>
          </div>
        )}
      </div>
    </header>
  );
};

export default Header;
