import React, { useEffect, useState, useRef } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import { CheckCircle, Package } from 'lucide-react';
import { motion } from 'framer-motion';
import api from '../utils/api';

const OrderConfirmation = () => {
  const [searchParams] = useSearchParams();
  const sessionId = searchParams.get('session_id');
  const [status, setStatus] = useState('checking');
  const [orderDetails, setOrderDetails] = useState(null);
  const pollCount = useRef(0);

  useEffect(() => {
    if (sessionId) {
      pollPaymentStatus();
    }
  }, [sessionId]);

  const pollPaymentStatus = async () => {
    if (pollCount.current >= 5) {
      setStatus('timeout');
      return;
    }

    try {
      const response = await api.get(`/api/payments/checkout/status/${sessionId}`);
      
      if (response.data.payment_status === 'paid') {
        setStatus('success');
        setOrderDetails(response.data);
      } else {
        pollCount.current += 1;
        setTimeout(pollPaymentStatus, 2000);
      }
    } catch (error) {
      console.error('Error checking payment status:', error);
      setStatus('error');
    }
  };

  if (status === 'checking') {
    return (
      <div className="min-h-screen flex items-center justify-center bg-neutral-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-gold mx-auto mb-6"></div>
          <p className="text-xl text-charcoal" style={{ fontFamily: 'Playfair Display, serif' }}>
            Vérification du paiement...
          </p>
        </div>
      </div>
    );
  }

  if (status === 'error' || status === 'timeout') {
    return (
      <div className="min-h-screen flex items-center justify-center bg-neutral-50">
        <div className="bg-white rounded-2xl p-12 max-w-md w-full text-center">
          <div className="w-16 h-16 bg-red-100 rounded-full flex items-center justify-center mx-auto mb-6">
            <Package className="h-8 w-8 text-red-500" />
          </div>
          <h2 className="text-3xl mb-4" style={{ fontFamily: 'Playfair Display, serif' }}>
            Erreur de paiement
          </h2>
          <p className="text-charcoal/70 mb-8">
            Une erreur est survenue lors de la vérification du paiement. Veuillez contacter le support.
          </p>
          <Link to="/" className="btn-primary">
            Retour à l'accueil
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-neutral-50 flex items-center justify-center py-12">
      <motion.div
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.5 }}
        className="bg-white rounded-2xl p-12 max-w-2xl w-full"
        data-testid="order-confirmation"
      >
        <div className="text-center">
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
            className="w-20 h-20 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-6"
          >
            <CheckCircle className="h-12 w-12 text-green-500" />
          </motion.div>
          
          <h1 className="text-4xl mb-4" style={{ fontFamily: 'Playfair Display, serif' }}>
            Commande confirmée !
          </h1>
          
          <p className="text-xl text-charcoal/70 mb-8">
            Merci pour votre commande. Vous allez recevoir un email de confirmation.
          </p>

          {orderDetails && (
            <div className="bg-primary-pink rounded-xl p-6 mb-8 text-left">
              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-charcoal/70">Montant total</span>
                  <span className="font-bold">{(orderDetails.amount_total / 100).toFixed(2)}€</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-charcoal/70">Statut</span>
                  <span className="badge badge-success">Payé</span>
                </div>
              </div>
            </div>
          )}

          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link to="/compte/commandes" className="btn-primary" data-testid="view-orders">
              Voir mes commandes
            </Link>
            <Link to="/boutique" className="btn-secondary">
              Continuer mes achats
            </Link>
          </div>
        </div>
      </motion.div>
    </div>
  );
};

export default OrderConfirmation;
