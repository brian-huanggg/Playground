# Build from the repository root: docker build -f domains/ordering/services/order-api/Dockerfile .
FROM golang:1.25 AS build
WORKDIR /src
COPY libs/go libs/go
COPY domains/ordering/services/order-api domains/ordering/services/order-api
WORKDIR /src/domains/ordering/services/order-api
RUN CGO_ENABLED=0 GOWORK=off go build -o /out/order-api ./cmd/order-api

FROM gcr.io/distroless/static-debian12:nonroot
COPY --from=build /out/order-api /order-api
ENTRYPOINT ["/order-api"]
