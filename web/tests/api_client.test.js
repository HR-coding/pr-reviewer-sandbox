import { test } from "node:test";
import assert from "node:assert/strict";

import { ApiError, createClient } from "../api_client.js";

function fakeFetch(status, body) {
  const calls = [];
  const fetchImpl = async (url, init) => {
    calls.push({ url: String(url), init });
    return { ok: status < 400, status, json: async () => body };
  };
  return { fetchImpl, calls };
}

test("sends the token and encodes the query", async () => {
  const { fetchImpl, calls } = fakeFetch(200, { books: [] });
  await createClient("https://lib.example", "t0k", fetchImpl).searchBooks("a&b");
  assert.equal(calls[0].url, "https://lib.example/books?q=a%26b");
  assert.equal(calls[0].init.headers.Authorization, "Bearer t0k");
});

test("non-2xx answers throw ApiError", async () => {
  const { fetchImpl } = fakeFetch(409, { error: "no copies left" });
  await assert.rejects(createClient("https://lib.example", "t", fetchImpl).borrow(1), (error) => {
    return error instanceof ApiError && error.status === 409 && error.message === "no copies left";
  });
});
