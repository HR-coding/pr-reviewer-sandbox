// minisort 1.2.0 (vendored, MIT). Stable merge sort.
export function sortBy(items, key) {
  return items.map((v, i) => [key(v), i, v]).sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : a[1] - b[1])).map((t) => t[2]);
}
