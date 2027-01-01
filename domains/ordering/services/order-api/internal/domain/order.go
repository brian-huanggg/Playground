// Package domain holds ordering business rules, free of transport and storage.
package domain

import (
	"errors"
	"regexp"
)

// ErrInvalidOrder reports input that breaks the ordering rules.
var ErrInvalidOrder = errors.New("invalid order")

var currencyCode = regexp.MustCompile(`^[A-Z]{3}$`)

// Order is a placed order.
type Order struct {
	ID          string `json:"orderId"`
	CustomerID  string `json:"customerId"`
	AmountCents int64  `json:"amountCents"`
	Currency    string `json:"currency"`
}

// Validate checks the ordering rules.
func (o Order) Validate() error {
	if o.CustomerID == "" || o.AmountCents < 1 || !currencyCode.MatchString(o.Currency) {
		return ErrInvalidOrder
	}
	return nil
}
