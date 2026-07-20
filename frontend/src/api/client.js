const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

export class ApiError extends Error {
  constructor(message, status = 0) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

export function parseStatements(value) {
  return value
    .split("\n")
    .map((text) => text.trim())
    .filter((text) => text.length >= 3)
    .map((text) => ({ text, source: "dashboard" }));
}

export async function analyzeFeedback(items, signal) {
  let response;
  try {
    response = await fetch(`${API_BASE_URL}/api/v1/analyze`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items }),
      signal,
    });
  } catch (error) {
    if (error.name === "AbortError") throw error;
    throw new ApiError("The API is unavailable. Confirm that the Python service is running.");
  }

  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new ApiError(body.detail ?? "Analysis failed. Please revise the input and retry.", response.status);
  }
  return response.json();
}

