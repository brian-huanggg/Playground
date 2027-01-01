// Command order-api serves the Order API.
package main

import (
	"context"
	"encoding/json"
	"flag"
	"net/http"
	"os"
	"time"

	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/adapters"
	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/application"
	"github.com/brian-huanggg/playground/domains/ordering/services/order-api/internal/domain"
	"github.com/brian-huanggg/playground/libs/go/observability"
)

func main() {
	once := flag.Bool("once", false, "place one order read from stdin, then exit")
	flag.Parse()

	// Events go to stdout, logs to stderr.
	log := observability.NewLogger(os.Stderr, "order-api")
	place := application.PlaceOrder{Publisher: adapters.NewStreamPublisher(os.Stdout)}

	if *once {
		var order domain.Order
		err := json.NewDecoder(os.Stdin).Decode(&order)
		if err == nil {
			_, err = place.Execute(context.Background(), order)
		}
		if err != nil {
			log.Error("place order", "error", err)
			os.Exit(1)
		}
		return
	}

	addr := os.Getenv("ADDR")
	if addr == "" {
		addr = ":8080"
	}
	server := &http.Server{
		Addr:              addr,
		Handler:           adapters.NewHandler(place, log),
		ReadHeaderTimeout: 5 * time.Second,
		ReadTimeout:       10 * time.Second,
	}
	log.Info("listening", "addr", addr)
	if err := server.ListenAndServe(); err != nil {
		log.Error("serve", "error", err)
		os.Exit(1)
	}
}
