.PHONY: build test lint run
build lint:
	npx --no-install tsc -p tsconfig.json
test:
	node --test "src/**/*.test.ts"
run:
	node src/main.ts
