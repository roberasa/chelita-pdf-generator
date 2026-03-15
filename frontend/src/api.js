const API_URL = "http://localhost:8000";

export const createDocument = async (data) => {
  const response = await fetch(`${API_URL}/create`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(data)
  });

  return response.json();
};

export const getDocument = async (code) => {
  const response = await fetch(`${API_URL}/document/${code}`);
  return response.json();
};