package adapters

import (
	"io"
	"log/slog"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/application"
)

func TestPlaceOrderStatus(t *testing.T) {
	handler := NewHandler(
		application.PlaceOrder{Publisher: NewStreamPublisher(io.Discard)},
		slog.New(slog.DiscardHandler),
	)
	for body, want := range map[string]int{
		`{"customerId":"c-1","amountCents":1,"currency":"TWD"}`: http.StatusCreated,
		`{"customerId":"c-1","amountCents":0,"currency":"TWD"}`: http.StatusBadRequest,
		`not json`: http.StatusBadRequest,
		`{"customerId":"c-1","amountCents":1,"currency":"TWD"} junk`:                                http.StatusBadRequest,
		`{"customerId":"c-1","amountCents":1,"currency":"TWD"}` + strings.Repeat(" ", maxBodyBytes): http.StatusBadRequest,
	} {
		rec := httptest.NewRecorder()
		handler.ServeHTTP(rec, httptest.NewRequest("POST", "/v1/orders", strings.NewReader(body)))
		if rec.Code != want {
			t.Errorf("%s: status = %d, want %d", body, rec.Code, want)
		}
	}
}
