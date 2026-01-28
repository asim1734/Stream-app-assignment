import axios from 'axios';
import * as SecureStore from 'expo-secure-store';

const API_URL = 'http://192.168.29.79:5000'; 

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 1. Interceptor: Attach Token to every request automatically
api.interceptors.request.use(async (config) => {
  const token = await SecureStore.getItemAsync('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// 2. Auth Services
export const login = async (email, password) => {
  const response = await api.post('/auth/login', { email, password });
  if (response.data.token) {
    // Store the token securely on the device
    await SecureStore.setItemAsync('token', response.data.token);
  }
  return response.data;
};

export const signup = async (name, email, password) => {
  return api.post('/auth/signup', { name, email, password });
};

export const logout = async () => {
  await SecureStore.deleteItemAsync('token');
  // Optional: Call backend logout endpoint if you want to invalidate it there too
  // await api.post('/auth/logout'); 
};

// 3. Data Services
export const getDashboard = async (page = 1) => {
  // Returns { data: [...videos], meta: {...} }
  const response = await api.get(`/dashboard?page=${page}`);
  return response.data;
};

export const getVideoToken = async (videoId) => {
  // This requests the "permission slip" to play the video
  // Returns { stream_url: "..." }
  const response = await api.get(`/video/${videoId}/token`);
  return response.data;
};

export const trackVideoView = async (videoId) => {
  return api.post(`/video/${videoId}/watch`);
};

export default api;