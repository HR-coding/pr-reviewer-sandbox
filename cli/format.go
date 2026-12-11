package main

import (
	"fmt"
	"strings"
)

// FormatBooks renders search results as aligned lines.
func FormatBooks(books []Book) string {
	if len(books) == 0 {
		return "No books found.\n"
	}
	var b strings.Builder
	for _, book := range books {
		fmt.Fprintf(&b, "%-6d %-40s %s (%d copies)\n", book.ID, truncate(book.Title, 40), book.Author, book.Copies)
	}
	return b.String()
}

func truncate(s string, n int) string {
	r := []rune(s)
	if len(r) <= n {
		return s
	}
	return string(r[:n-1]) + "…"
}
