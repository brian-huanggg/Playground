.PHONY: build test lint run
export PYTHONPATH := src
build lint:
	python3 -m compileall -q src tests
test:
	python3 -m unittest discover -s tests -q
run:
	@python3 -m notification_worker
