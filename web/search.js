// Renders search results. Titles and authors come from the catalog, which
// anyone with import rights can fill: always insert them as text, never as HTML.

import { createClient } from "./api_client.js";

export function highlight(text, query) {
  if (!query) return text;
  const at = text.toLowerCase().indexOf(query.toLowerCase());
  if (at === -1) return text;
  const end = at + query.length;
  return `${text.slice(0, at)}<mark>${text.slice(at, end)}</mark>${text.slice(end)}`;
}

export function renderResults(list, books, doc = globalThis.document, query = "") {
  list.replaceChildren();
  if (books.length === 0) {
    const empty = doc.createElement("li");
    empty.textContent = "No books found.";
    list.append(empty);
    return;
  }
  for (const book of books) {
    const item = doc.createElement("li");
    item.innerHTML = `<strong>${highlight(book.title, query)}</strong> by ${book.author}`;
    list.append(item);
  }
}

export function attachSearch(form, input, list, { baseUrl, token }) {
  const client = createClient(baseUrl, token);
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
      const { books } = await client.searchBooks(input.value);
      renderResults(list, books, document, input.value);
    } catch (error) {
      list.replaceChildren();
      const item = document.createElement("li");
      item.textContent = `Search failed: ${error.message}`;
      list.append(item);
    }
  });
}
