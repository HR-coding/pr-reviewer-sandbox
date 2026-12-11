package main

import (
	"testing"
	"time"
)

func TestValidateTimeout(t *testing.T) {
	for _, tc := range []struct {
		d  time.Duration
		ok bool
	}{
		{time.Second, true},
		{maxTimeout, true},
		{0, false},
		{-time.Second, false},
		{maxTimeout + time.Nanosecond, false},
	} {
		if err := validateTimeout(tc.d); (err == nil) != tc.ok {
			t.Errorf("validateTimeout(%s) = %v", tc.d, err)
		}
	}
}
