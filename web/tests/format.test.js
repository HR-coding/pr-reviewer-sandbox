import { test } from "node:test";
import assert from "node:assert/strict";

import { formatDueDate, formatFine, isOverdue } from "../format.js";
import { loanLines, sortLoans } from "../loans_view.js";

test("due dates are shown in UTC", () => {
  assert.equal(formatDueDate("2026-03-16T23:30:00+00:00"), "16 Mar 2026");
});

test("fines are formatted from exact cents", () => {
  assert.equal(formatFine("0.75"), "€0.75");
  assert.throws(() => formatFine("0.7"), RangeError);
});

test("overdue loans come first", () => {
  const now = new Date("2026-03-10T00:00:00Z");
  const loans = [
    { title: "Emma", due_at: "2026-03-20T00:00:00+00:00" },
    { title: "Dune", due_at: "2026-03-01T00:00:00+00:00" },
  ];
  assert.deepEqual(sortLoans(loans, now).map((l) => l.title), ["Dune", "Emma"]);
  assert.match(loanLines(loans, now)[0], /OVERDUE/);
  assert.equal(isOverdue("2026-03-20T00:00:00Z", now), false);
});
