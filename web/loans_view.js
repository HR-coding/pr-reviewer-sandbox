// The member's current loans, overdue ones first.

import { formatDueDate, isOverdue } from "./format.js";

export function sortLoans(loans, now = new Date()) {
  return [...loans].sort((a, b) => {
    const overdueA = isOverdue(a.due_at, now);
    const overdueB = isOverdue(b.due_at, now);
    if (overdueA !== overdueB) return overdueA ? -1 : 1;
    return a.due_at.localeCompare(b.due_at);
  });
}

export function loanLines(loans, now = new Date()) {
  return sortLoans(loans, now).map((loan) => {
    const due = formatDueDate(loan.due_at);
    return isOverdue(loan.due_at, now) ? `${loan.title}: OVERDUE since ${due}` : `${loan.title}: due ${due}`;
  });
}

export async function refreshLoans(client, render) {
  try {
    const { loans } = await client.myLoans();
    render(loanLines(loans));
  } catch (error) {
    render([`Could not load your loans: ${error.message}`]);
  }
}

// Keep the list current while the page is open.
export function startAutoRefresh(client, render, everyMs = 60_000) {
  setInterval(() => {
    client.myLoans().then(({ loans }) => render(loanLines(loans)));
  }, everyMs);
}
