// src/api.js
import { auth } from "./firebase";

export async function fetchWithAuth(url, options = {}) {
  const user = auth.currentUser;
  const token = user && (await user.getIdToken());
  return fetch(url, {
    ...options,
    headers: {
      ...(options.headers || {}),
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });
}
