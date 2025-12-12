export const SHIPPING_METHODS = [
  {
    id: 'colissimo',
    name: 'Colissimo Standard',
    carrier: 'colissimo',
    price: 4.90,
    estimated_days: '2-3 jours',
    description: 'Livraison à domicile sous 2-3 jours ouvrés'
  },
  {
    id: 'colissimo_express',
    name: 'Colissimo Express',
    carrier: 'colissimo',
    price: 9.90,
    estimated_days: '24h',
    description: 'Livraison express en 24h ouvrées'
  },
  {
    id: 'relay',
    name: 'Point Relais',
    carrier: 'mondialrelay',
    price: 3.90,
    estimated_days: '3-5 jours',
    description: 'Retrait en point relais sous 3-5 jours'
  }
];

export const ORDER_STATUS = {
  pending: { label: 'En attente', color: 'gray' },
  processing: { label: 'En traitement', color: 'blue' },
  shipped: { label: 'Expédiée', color: 'purple' },
  delivered: { label: 'Livrée', color: 'green' },
  cancelled: { label: 'Annulée', color: 'red' }
};

export const AUTH_REDIRECT_URL = 'https://auth.emergentagent.com';
