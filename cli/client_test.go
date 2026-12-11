package main

import (
	"context"
	"errors"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"
)

func TestSearchBooksSendsTokenAndDecodes(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("Authorization") != "Bearer t0k" {
			t.Errorf("missing token")
		}
		if r.URL.Query().Get("q") != "a&b" {
			t.Errorf("query = %q", r.URL.Query().Get("q"))
		}
		w.Write([]byte(`{"books":[{"id":1,"title":"Dune","author":"Herbert","copies":2}]}`))
	}))
	defer srv.Close()

	books, err := NewClient(srv.URL, "t0k", time.Second).SearchBooks(context.Background(), "a&b")
	if err != nil || len(books) != 1 || books[0].Title != "Dune" {
		t.Fatalf("books=%v err=%v", books, err)
	}
}

func TestErrorStatusBecomesAPIError(t *testing.T) {
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.WriteHeader(http.StatusForbidden)
		w.Write([]byte(`{"error":"admin only"}`))
	}))
	defer srv.Close()

	_, err := NewClient(srv.URL, "", time.Second).SearchBooks(context.Background(), "x")
	var apiErr *APIError
	if !errors.As(err, &apiErr) || apiErr.Status != 403 || apiErr.Message != "admin only" {
		t.Fatalf("err = %v", err)
	}
}

func TestFormatBooks(t *testing.T) {
	if FormatBooks(nil) != "No books found.\n" {
		t.Fatal("empty list")
	}
	if got := truncate("abcdef", 4); got != "abc…" {
		t.Fatalf("truncate = %q", got)
	}
}
