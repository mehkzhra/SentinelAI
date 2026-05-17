import { useState } from 'react';

export default function useAuth() {
  const [token, setToken] = useState(localStorage.getItem('token'));

  const saveToken = (newToken) => {
    localStorage.setItem('token', newToken);
    setToken(newToken);
  };

  const logout = () => {
    localStorage.removeItem('token');
    setToken(null);
  };

  return { token, saveToken, logout };
}