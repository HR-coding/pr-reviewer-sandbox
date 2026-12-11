package main

import (
	"fmt"
	"time"
)

const maxTimeout = 5 * time.Minute

// validateTimeout refuses timeouts that are zero, negative or unreasonably long.
func validateTimeout(d time.Duration) error {
	if d <= 0 {
		return fmt.Errorf("-timeout must be positive, got %s", d)
	}
	if d > maxTimeout {
		return fmt.Errorf("-timeout must be at most %s, got %s", maxTimeout, d)
	}
	return nil
}
