// Package observability holds the logging setup shared by Go services.
package observability

import (
	"io"
	"log/slog"
)

// NewLogger returns a JSON logger tagged with the service name.
func NewLogger(w io.Writer, service string) *slog.Logger {
	return slog.New(slog.NewJSONHandler(w, nil)).With("service", service)
}
