const API_URL = import.meta.env.VITE_API || "http://localhost:8000";

async function handleResponse(res) {
  if (!res.ok) {
    const message = await res.text();
    throw new Error(message || "Request failed");
  }
  return res.json();
}

export async function fetchMenu() {
  const res = await fetch(`${API_URL}/menu`);
  return handleResponse(res);
}

export async function createOrder(payload) {
  const res = await fetch(`${API_URL}/orders`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return handleResponse(res);
}

export async function payOrder(orderId, payload) {
  const res = await fetch(`${API_URL}/orders/${orderId}/pay`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return handleResponse(res);
}
