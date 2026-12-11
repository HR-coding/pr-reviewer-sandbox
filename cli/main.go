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
	flag.Parse()

	if flag.NArg() < 2 || (flag.Arg(0) != "search" && flag.Arg(0) != "export") {
		fmt.Fprintln(os.Stderr, "usage: library [-server URL] search QUERY | export NAME")
		os.Exit(2)
	}

	client := NewClient(*server, os.Getenv("LIBRARY_TOKEN"), 10*time.Second)
	if flag.Arg(0) == "export" {
		if err := client.DownloadExport(flag.Arg(1), flag.Arg(1)); err != nil {
			fmt.Fprintln(os.Stderr, "export failed:", err)
			os.Exit(1)
		}
		return
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Second)
	defer cancel()

	books, err := client.SearchBooks(ctx, flag.Arg(1))
	if err != nil {
		fmt.Fprintln(os.Stderr, "search failed:", err)
		os.Exit(1)
	}
	fmt.Print(FormatBooks(books))
}
