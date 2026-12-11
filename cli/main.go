// Command library is a small terminal client for the library API.
package main

import (
	"context"
	"flag"
	"fmt"
	"os"
	"time"
)

func main() {
	server := flag.String("server", "http://127.0.0.1:8080", "API base URL")
	timeout := flag.Duration("timeout", 10*time.Second, "time limit for each request")
	flag.Parse()

	if err := validateTimeout(*timeout); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}

	if flag.NArg() < 2 || flag.Arg(0) != "search" {
		fmt.Fprintln(os.Stderr, "usage: library [-server URL] search QUERY")
		os.Exit(2)
	}

	client := NewClient(*server, os.Getenv("LIBRARY_TOKEN"), *timeout)
	ctx, cancel := context.WithTimeout(context.Background(), *timeout+5*time.Second)
	defer cancel()

	books, err := client.SearchBooks(ctx, flag.Arg(1))
	if err != nil {
		fmt.Fprintln(os.Stderr, "search failed:", err)
		os.Exit(1)
	}
	fmt.Print(FormatBooks(books))
}
