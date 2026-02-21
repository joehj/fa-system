import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  if (typeof window !== 'undefined') {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      if (typeof window !== 'undefined') {
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export default api;

export const authAPI = {
  register: (data: { username: string; password: string; email?: string; phone?: string }) =>
    api.post('/auth/register', data),
  login: (data: { account: string; password: string }) =>
    api.post('/auth/login', data),
  logout: () => api.post('/auth/logout'),
};

export const userAPI = {
  getCurrentUser: () => api.get('/users/me'),
  updateUser: (data: any) => api.put('/users/me', data),
};

export const projectAPI = {
  getList: (params?: any) => api.get('/projects', { params }),
  getById: (id: number) => api.get(`/projects/${id}`),
  create: (data: any) => api.post('/projects', data),
  update: (id: number, data: any) => api.put(`/projects/${id}`, data),
  delete: (id: number) => api.delete(`/projects/${id}`),
  favorite: (id: number) => api.post(`/projects/${id}/favorite`),
  unfavorite: (id: number) => api.delete(`/projects/${id}/favorite`),
};

export const investorAPI = {
  getList: (params?: any) => api.get('/investors', { params }),
  getById: (id: number) => api.get(`/investors/${id}`),
  create: (data: any) => api.post('/investors', data),
  update: (id: number, data: any) => api.put(`/investors/${id}`, data),
  delete: (id: number) => api.delete(`/investors/${id}`),
  favorite: (id: number) => api.post(`/investors/${id}/favorite`),
};

export const matchAPI = {
  matchProject: (projectId: number, weights?: any) => 
    api.post(`/matches/project/${projectId}`, weights || {}),
  getList: (params?: any) => api.get('/matches', { params }),
};
