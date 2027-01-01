// Package adapters connects the use cases to the outside world.
package adapters

import (
	"context"
	"encoding/json"
	"io"
	"sync"

	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/domain"
)

// StreamPublisher writes events as JSON lines. It stands in for a broker.
type StreamPublisher struct {
	mu  sync.Mutex
	out io.Writer
}

// NewStreamPublisher publishes to out.
func NewStreamPublisher(out io.Writer) *StreamPublisher {
	return &StreamPublisher{out: out}
}

// OrderPlaced emits an order.placed.v1 event.
func (p *StreamPublisher) OrderPlaced(_ context.Context, order domain.Order) error {
	p.mu.Lock()
	defer p.mu.Unlock()
	return json.NewEncoder(p.out).Encode(struct {
		Type string `json:"type"`
		domain.Order
	}{"order.placed.v1", order})
}
