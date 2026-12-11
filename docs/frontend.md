# Web client guidelines

## Rendering untrusted text

Book titles, authors and member names are data entered by people. Insert them
with `textContent` or `document.createTextNode()`. Never put them in
`innerHTML`, `outerHTML`, `insertAdjacentHTML` or a template string that becomes
HTML: a title like `<img src=x onerror=...>` would run as script.

## Fetch and errors

Every API call goes through `api_client.js`, which throws `ApiError` on non-2xx
answers. Always `await` the call inside `try`/`catch` and show the user a
message; never leave a promise without a handler (`fetch(...).then(...)` with no
`catch`, or an `async` callback whose errors nobody sees).

## Formatting

Format dates with `formatDueDate()` (UTC) and money with `formatFine()`, which
takes exact cents as a string. Don't do arithmetic on money in the browser.
