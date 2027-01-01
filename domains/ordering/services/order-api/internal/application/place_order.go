// Package application implements the ordering use cases.
package application

import (
	"context"
	"crypto/rand"

	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/domain"
)

// Publisher announces placed orders to other services.
type Publisher interface {
	OrderPlaced(ctx context.Context, order domain.Order) error
}

// PlaceOrder validates an order, assigns its ID and publishes it.
type PlaceOrder struct{ Publisher Publisher }

// Execute runs the use case.
func (u PlaceOrder) Execute(ctx context.Context, order domain.Order) (domain.Order, error) {
	if err := order.Validate(); err != nil {
		return domain.Order{}, err
	}
	order.ID = rand.Text()
	if err := u.Publisher.OrderPlaced(ctx, order); err != nil {
		return domain.Order{}, err
	}
	return order, nil
}
