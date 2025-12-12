import React, { useEffect, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../../utils/api';
import { useAuth } from '../../hooks/useAuth';

const AuthCallback = () => {
  const navigate = useNavigate();
  const { checkAuth } = useAuth();
  const hasProcessed = useRef(false);

  useEffect(() => {
    if (hasProcessed.current) return;
    hasProcessed.current = true;

    const processCallback = async () => {
      try {
        // Récupérer le session_id depuis l'URL fragment
        const hash = window.location.hash.substring(1);
        const params = new URLSearchParams(hash);
        const sessionId = params.get('session_id');

        if (!sessionId) {
          console.error('No session_id found');
          navigate('/');
          return;
        }

        // Échanger le session_id contre un session_token
        const response = await api.post('/api/auth/google/callback', {
          session_id: sessionId
        });

        // Le cookie est déjà défini par le backend
        // Mettre à jour le contexte auth
        await checkAuth();

        // Rediriger vers la boutique
        navigate('/boutique', { replace: true, state: { user: response.data.user } });
      } catch (error) {
        console.error('Auth callback error:', error);
        navigate('/');
      }
    };

    processCallback();
  }, [navigate, checkAuth]);

  return (
    <div className="min-h-screen flex items-center justify-center bg-primary-pink">
      <div className="text-center">
        <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-gold mb-4"></div>
        <p className="text-charcoal" style={{ fontFamily: 'Playfair Display, serif' }}>
          Connexion en cours...
        </p>
      </div>
    </div>
  );
};

export default AuthCallback;
