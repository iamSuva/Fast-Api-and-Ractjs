import React, { createContext, useContext, useState, useEffect } from "react";

const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [accessToken, setAccessToken] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const refreshToken = async () => {
      try {
        const res = await fetch("http://localhost:8000/auth/refresh", {
          method: "GET",
          credentials: "include", // send HTTP-only cookie
        });
        const data = await res.json();
        if (res.ok) {
          setAccessToken(data.access_token);
        } else {
          setAccessToken(null);
        }
      } catch (err) {
        setAccessToken(null);
      } finally {
        setLoading(false);
      }
    };
    refreshToken();
  }, []);

  return (
    <AuthContext.Provider value={{ accessToken, setAccessToken, loading }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
