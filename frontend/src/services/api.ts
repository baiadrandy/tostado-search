import axios, { AxiosInstance } from "axios";

class SearchAPI {
  private client: AxiosInstance;

  constructor() {
    // Get backend URL from environment or use default
    const backendUrl = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

    this.client = axios.create({
      baseURL: backendUrl,
      timeout: 30000,
      headers: {
        "Content-Type": "application/json",
      },
    });

    // Add request interceptor to include Bearer token
    this.client.interceptors.request.use((config) => {
      const token = localStorage.getItem("auth_token");
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });

    // Add response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          // Handle unauthorized - in dev mode just warn
          console.warn("Unauthorized - token may have expired");
          localStorage.removeItem("auth_token");
          // Don't redirect in dev/test mode
        }
        return Promise.reject(error);
      },
    );
  }

  async search(request: any) {
    const response = await this.client.post("/api/v1/search", request);
    return response.data;
  }

  async healthCheck() {
    const response = await this.client.get("/health");
    return response.data;
  }
}

export const searchAPI = new SearchAPI();
