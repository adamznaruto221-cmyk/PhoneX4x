CC ?= gcc
CFLAGS ?= -O2 -Wall -Wextra -std=c11

SRC_CORE := $(wildcard src/core/*.c)
TEST_SRC := tests/host_test.c

.PHONY: all test check clean

all: test

test: $(TEST_SRC) $(SRC_CORE)
	@if [ -f "$(TEST_SRC)" ]; then \
		$(CC) $(CFLAGS) -Isrc/core $(TEST_SRC) $(SRC_CORE) -o /tmp/phonex4_host_test && /tmp/phonex4_host_test; \
	else \
		echo "No host_test.c yet, skipping C test binary"; \
	fi

check: test
	@bash scripts/build_pkg.sh

clean:
	@rm -f /tmp/phonex4_host_test
  
