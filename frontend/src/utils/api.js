import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const api = axios.create({
  baseURL: API_URL,
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Intercepteur pour ajouter le session_id des guests
api.interceptors.request.use((config) => {
  const sessionId = localStorage.getItem('guest_session_id');
  if (sessionId && !document.cookie.includes('session_token')) {
    config.headers['X-Session-ID'] = sessionId;
  }
  return config;
});

export default api;
