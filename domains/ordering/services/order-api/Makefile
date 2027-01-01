.PHONY: build test lint run
build:
	go build -o bin/order-api ./cmd/order-api
test:
	go test ./...
lint:
	test -z "$$(gofmt -l .)"
	go vet ./...
run:
	go run ./cmd/order-api
