import axios from 'axios';

const apiClient = axios.create({
  baseURL: "http://localhost:8005", // BACKEND_PORT と合わせる
  headers: {
    'Content-Type': 'application/json',
  },
});

// リクエストインターセプター：トークンがあれば自動で付与
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token && config.headers) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default apiClient;