import React from 'react';
import { BrowserRouter as Router, Routes, Route, useLocation } from 'react-router-dom';
import { Toaster } from 'sonner';
import { AuthProvider } from './hooks/useAuth';
import { CartProvider } from './hooks/useCart';

// Layout
import Layout from './components/layout/Layout';

// Pages
import Home from './pages/Home';
import Catalog from './pages/Catalog';
import ProductPage from './pages/ProductPage';
import Cart from './pages/Cart';
import Checkout from './pages/Checkout';
import OrderConfirmation from './pages/OrderConfirmation';
import Account from './pages/Account';
import AuthCallback from './components/auth/AuthCallback';
import Legal from './pages/Legal';

import './App.css';

function AppRouter() {
  const location = useLocation();
  
  // Gérer le callback Google OAuth en priorité
  if (location.pathname === '/auth/callback') {
    return <AuthCallback />;
  }
  
  return (
    <Routes>
      <Route path="/" element={<Layout />}>
        <Route index element={<Home />} />
        <Route path="boutique" element={<Catalog />} />
        <Route path="categorie/:slug" element={<Catalog />} />
        <Route path="produit/:slug" element={<ProductPage />} />
        <Route path="panier" element={<Cart />} />
        <Route path="commande" element={<Checkout />} />
        <Route path="commande/confirmation" element={<OrderConfirmation />} />
        <Route path="compte/*" element={<Account />} />
        <Route path="mentions-legales" element={<Legal page="mentions" />} />
        <Route path="cgv" element={<Legal page="cgv" />} />
        <Route path="confidentialite" element={<Legal page="privacy" />} />
      </Route>
    </Routes>
  );
}

function App() {
  return (
    <Router>
      <AuthProvider>
        <CartProvider>
          <AppRouter />
          <Toaster 
            position="top-right" 
            expand={true}
            richColors
            toastOptions={{
              style: {
                fontFamily: 'Manrope, sans-serif',
              },
            }}
          />
        </CartProvider>
      </AuthProvider>
    </Router>
  );
}

export default App;
