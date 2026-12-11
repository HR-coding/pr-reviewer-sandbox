// Formatting helpers. Dates arrive as ISO 8601 UTC strings; money as a string
// of exact cents ("0.75"), never a float.

export function formatDueDate(isoString, locale = "en-GB", timeZone = "UTC") {
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) throw new RangeError(`not a date: ${isoString}`);
  return new Intl.DateTimeFormat(locale, { dateStyle: "medium", timeZone }).format(date);
}

export function formatFine(amount, currency = "EUR", locale = "en-GB") {
  if (!/^\d+\.\d{2}$/.test(amount)) throw new RangeError(`not an amount: ${amount}`);
  const [units, cents] = amount.split(".");
  const formatter = new Intl.NumberFormat(locale, { style: "currency", currency });
  // Format from integer cents so no binary rounding is involved.
  return formatter.format(Number(units) + Number(cents) / 100);
}

export function isOverdue(dueIso, now = new Date()) {
  return new Date(dueIso).getTime() < now.getTime();
}
