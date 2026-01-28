import axios from 'axios';
import * as SecureStore from 'expo-secure-store';
import { router } from 'expo-router'; // Import router to redirect

const API_URL = 'http://192.168.29.79:5000'; 

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 1. Request Interceptor (Existing)
api.interceptors.request.use(async (config) => {
  const token = await SecureStore.getItemAsync('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// 2. ✅ NEW: Response Interceptor (Global Error Handling)
api.interceptors.response.use(
  (response) => response, // Return successful responses as is
  async (error) => {
    // Check if error is 401 (Unauthorized) which means Token Expired or Invalid
    if (error.response && error.response.status === 401) {
      console.log("Session expired. Logging out...");
      
      // Clear bad token
      await SecureStore.deleteItemAsync('token');
      
      // Force user to Login Screen
      // We use setTimeout to ensure navigation happens after current stack clears
      setTimeout(() => {
        router.replace('/'); 
      }, 100);
    }
    return Promise.reject(error);
  }
);

export const login = async (email, password) => {
  const response = await api.post('/auth/login', { email, password });
  if (response.data.token) {
    await SecureStore.setItemAsync('token', response.data.token);
  }
  return response.data;
};

export const signup = async (name, email, password) => {
  return api.post('/auth/signup', { name, email, password });
};

export const logout = async () => {
  await SecureStore.deleteItemAsync('token');
};

export const getDashboard = async (page = 1) => {
  const response = await api.get(`/dashboard?page=${page}`);
  return response.data;
};

export const getVideoToken = async (videoId) => {
  const response = await api.get(`/video/${videoId}/token`);
  return response.data;
};

export const trackVideoView = async (videoId) => {
  return api.post(`/video/${videoId}/watch`);
};

export default api;