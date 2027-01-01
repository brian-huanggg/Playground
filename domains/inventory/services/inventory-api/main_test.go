package main

import (
	"net/http/httptest"
	"testing"
)

func TestRoutes(t *testing.T) {
	for path, status := range map[string]int{"/healthz": 200, "/v1/stock/demo": 200, "/v1/stock/unknown": 404} {
		w := httptest.NewRecorder()
		routes().ServeHTTP(w, httptest.NewRequest("GET", path, nil))
		if w.Code != status {
			t.Errorf("%s returned %d, want %d", path, w.Code, status)
		}
	}
}
