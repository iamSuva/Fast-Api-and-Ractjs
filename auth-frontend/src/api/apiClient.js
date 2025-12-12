import { useAuth } from "../auth/AuthContext";

export function useApiClient() {
  const { accessToken, setAccessToken } = useAuth();

  const apiFetch = async (endpoint, options = {}) => {
    const url = "http://localhost:8000" + endpoint;

    if (!options.headers) options.headers = {};
    if (accessToken) options.headers["Authorization"] = `Bearer ${accessToken}`;
    options.credentials = "include"; 

    let res = await fetch(url, options);

    // Retry if access token expired
    if (res.status === 401) {
      const refreshRes = await fetch("http://localhost:8000/auth/refresh", {
        method: "GET",
        credentials: "include",
      });
      const refreshData = await refreshRes.json();

      if (refreshRes.ok) {
        setAccessToken(refreshData.access_token);
        if (!options.headers) options.headers = {};
        options.headers["Authorization"] = `Bearer ${refreshData.access_token}`;
        res = await fetch(url, options); // retry original request
      } else {
        setAccessToken(null);
        throw new Error("Unauthorized. Please login again.");
      }
    }

    const data = await res.json();
    return { status: res.status, data };
  };

  return apiFetch;
}
