// Renders search results. Titles and authors come from the catalog, which
// anyone with import rights can fill: always insert them as text, never as HTML.

import { createClient } from "./api_client.js";

export function renderResults(list, books, doc = globalThis.document) {
  list.replaceChildren();
  if (books.length === 0) {
    const empty = doc.createElement("li");
    empty.textContent = "No books found.";
    list.append(empty);
    return;
  }
  for (const book of books) {
    const item = doc.createElement("li");
    const title = doc.createElement("strong");
    title.textContent = book.title;
    item.append(title, doc.createTextNode(` by ${book.author}`));
    list.append(item);
  }
}

export function attachSearch(form, input, list, { baseUrl, token }) {
  const client = createClient(baseUrl, token);
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
      const { books } = await client.searchBooks(input.value);
      renderResults(list, books);
    } catch (error) {
      list.replaceChildren();
      const item = document.createElement("li");
      item.textContent = `Search failed: ${error.message}`;
      list.append(item);
    }
  });
}
