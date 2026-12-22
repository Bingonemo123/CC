CC=gcc
CFLAGS=-O3 -march=native -fopenmp -Wall -Wextra -Wno-unused-function -Wno-unused-variable
BINS=bin/pair bin/win bin/chain bin/landing bin/passage bin/floor bin/stages bin/inv_density bin/levels bin/three_mean bin/tree_gap
all: $(BINS)
bin/%: src/%.c src/core.h src/big.h
	@mkdir -p bin
	$(CC) $(CFLAGS) -o $@ $< -lm
clean:
	rm -rf bin
