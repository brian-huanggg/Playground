package adapters

import (
	"bytes"
	"context"
	"encoding/json"
	"os"
	"reflect"
	"testing"

	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/domain"
)

func TestOrderPlacedMatchesContractExample(t *testing.T) {
	raw, err := os.ReadFile("../../../../../../contracts/events/order/order-placed.v1.example.json")
	if err != nil {
		t.Fatal(err)
	}
	var out bytes.Buffer
	order := domain.Order{ID: "o-123", CustomerID: "c-1", AmountCents: 1200, Currency: "TWD"}
	if err := NewStreamPublisher(&out).OrderPlaced(context.Background(), order); err != nil {
		t.Fatal(err)
	}
	var want, got map[string]any
	if err := json.Unmarshal(raw, &want); err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(out.Bytes(), &got); err != nil {
		t.Fatal(err)
	}
	if !reflect.DeepEqual(want, got) {
		t.Fatalf("event = %v, want %v", got, want)
	}
}
