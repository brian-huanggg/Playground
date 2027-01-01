package adapters

import (
	"encoding/json"
	"errors"
	"io"
	"log/slog"
	"net/http"

	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/application"
	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/domain"
)

const maxBodyBytes = 1 << 16

// NewHandler serves the Order API described in contracts/openapi.
func NewHandler(place application.PlaceOrder, log *slog.Logger) http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /healthz", func(w http.ResponseWriter, _ *http.Request) {
		w.WriteHeader(http.StatusOK)
	})
	mux.HandleFunc("POST /v1/orders", func(w http.ResponseWriter, r *http.Request) {
		var order domain.Order
		body := http.MaxBytesReader(w, r.Body, maxBodyBytes)
		decoder := json.NewDecoder(body)
		err := decoder.Decode(&order)
		// Nothing may follow the order, and the whole body must fit the limit.
		if err != nil || decoder.Decode(&struct{}{}) != io.EOF {
			http.Error(w, "invalid JSON", http.StatusBadRequest)
			return
		}
		placed, err := place.Execute(r.Context(), order)
		switch {
		case errors.Is(err, domain.ErrInvalidOrder):
			http.Error(w, err.Error(), http.StatusBadRequest)
		case err != nil:
			log.Error("place order", "error", err)
			http.Error(w, "internal error", http.StatusInternalServerError)
		default:
			w.Header().Set("Content-Type", "application/json")
			w.WriteHeader(http.StatusCreated)
			if err := json.NewEncoder(w).Encode(placed); err != nil {
				log.Error("write response", "error", err)
			}
		}
	})
	return mux
}
