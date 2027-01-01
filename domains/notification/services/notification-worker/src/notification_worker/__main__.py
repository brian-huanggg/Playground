import sys

from .adapters.stream import consume

sys.exit(1 if consume(sys.stdin, sys.stdout) else 0)
