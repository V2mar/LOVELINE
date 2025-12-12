import React from 'react';
import { Link, Routes, Route, Navigate } from 'react-router-dom';
import { User, Package, Heart, Settings } from 'lucide-react';
import { useAuth } from '../hooks/useAuth';

const Account = () => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-gold"></div>
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/" replace />;
  }

  return (
    <div className="min-h-screen bg-neutral-50">
      <div className="container-elegant py-12">
        <h1 className="text-4xl mb-12" style={{ fontFamily: 'Playfair Display, serif' }} data-testid="account-title">
          Mon Compte
        </h1>

        <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
          {/* Sidebar */}
          <aside className="lg:col-span-1">
            <div className="bg-white rounded-2xl p-6 sticky top-24">
              <nav className="space-y-2">
                <Link
                  to="/compte"
                  className="flex items-center space-x-3 px-4 py-3 rounded-xl hover:bg-primary-pink transition-colors"
                  data-testid="account-profile-link"
                >
                  <User className="h-5 w-5" />
                  <span>Profil</span>
                </Link>
                <Link
                  to="/compte/commandes"
                  className="flex items-center space-x-3 px-4 py-3 rounded-xl hover:bg-primary-pink transition-colors"
                  data-testid="account-orders-link"
                >
                  <Package className="h-5 w-5" />
                  <span>Mes Commandes</span>
                </Link>
                <Link
                  to="/compte/favoris"
                  className="flex items-center space-x-3 px-4 py-3 rounded-xl hover:bg-primary-pink transition-colors"
                  data-testid="account-wishlist-link"
                >
                  <Heart className="h-5 w-5" />
                  <span>Mes Favoris</span>
                </Link>
              </nav>
            </div>
          </aside>

          {/* Content */}
          <div className="lg:col-span-3">
            <Routes>
              <Route index element={<ProfileView user={user} />} />
              <Route path="commandes" element={<OrdersView />} />
              <Route path="favoris" element={<WishlistView />} />
            </Routes>
          </div>
        </div>
      </div>
    </div>
  );
};

const ProfileView = ({ user }) => (
  <div className="bg-white rounded-2xl p-8">
    <h2 className="text-2xl mb-6" style={{ fontFamily: 'Playfair Display, serif' }}>
      Informations personnelles
    </h2>
    <div className="space-y-4">
      <div>
        <label className="block text-sm font-medium text-charcoal/70 mb-2">Nom</label>
        <p className="text-lg">{user.name}</p>
      </div>
      <div>
        <label className="block text-sm font-medium text-charcoal/70 mb-2">Email</label>
        <p className="text-lg">{user.email}</p>
      </div>
      <div>
        <label className="block text-sm font-medium text-charcoal/70 mb-2">Rôle</label>
        <span className="badge badge-pink">{user.role}</span>
      </div>
    </div>
  </div>
);

const OrdersView = () => (
  <div className="bg-white rounded-2xl p-8">
    <h2 className="text-2xl mb-6" style={{ fontFamily: 'Playfair Display, serif' }}>
      Mes Commandes
    </h2>
    <div className="empty-state">
      <Package className="h-16 w-16 text-neutral-300 mb-4" />
      <p className="text-charcoal/60">Aucune commande pour le moment</p>
    </div>
  </div>
);

const WishlistView = () => (
  <div className="bg-white rounded-2xl p-8">
    <h2 className="text-2xl mb-6" style={{ fontFamily: 'Playfair Display, serif' }}>
      Mes Favoris
    </h2>
    <div className="empty-state">
      <Heart className="h-16 w-16 text-neutral-300 mb-4" />
      <p className="text-charcoal/60">Aucun favori enregistré</p>
    </div>
  </div>
);

export default Account;
