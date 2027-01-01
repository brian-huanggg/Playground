SERVICES := $(patsubst %/service.toml,%,$(wildcard apps/*/service.toml domains/*/services/*/service.toml))
GO_LIBS := $(patsubst %/go.mod,%,$(wildcard libs/go/*/go.mod))

.PHONY: setup check boundaries lint test build demo
setup:
	npm ci

boundaries:
	python3 tools/check_boundaries.py
	python3 -m unittest discover -s tools/tests -q

lint test build:
	@for s in $(SERVICES); do $(MAKE) -C $$s $@ || exit 1; done
	@if [ "$@" != build ]; then $(MAKE) $@-libs; fi

.PHONY: lint-libs test-libs
lint-libs:
	@for m in $(GO_LIBS); do (cd $$m && go vet ./...) || exit 1; done

test-libs:
	@for m in $(GO_LIBS); do (cd $$m && go test ./...) || exit 1; done

check: boundaries lint test build

demo: SHELL := bash
demo: .SHELLFLAGS := -o pipefail -c
demo:
	@echo '{"customerId":"c-1","amountCents":1200,"currency":"TWD"}' \
	  | go run ./domains/ordering/services/order-api/cmd/order-api -once \
	  | $(MAKE) -s -C domains/notification/services/notification-worker run
