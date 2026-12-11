// Small fetch wrapper for the library API. Every call checks the status and
// throws an ApiError the caller must handle.

export class ApiError extends Error {
  constructor(status, message) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

export function createClient(baseUrl, token, fetchImpl = globalThis.fetch) {
  async function request(method, path, body) {
    const headers = { Accept: "application/json" };
    if (token) headers.Authorization = `Bearer ${token}`;
    if (body !== undefined) headers["Content-Type"] = "application/json";

    const response = await fetchImpl(new URL(path, baseUrl), {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
      throw new ApiError(response.status, data.error ?? `HTTP ${response.status}`);
    }
    return data;
  }

  return {
    searchBooks: (query) => request("GET", `/books?q=${encodeURIComponent(query)}`),
    borrow: (bookId) => request("POST", `/books/${encodeURIComponent(bookId)}/loans`),
    myLoans: () => request("GET", "/me/loans"),
  };
}
