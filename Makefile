CC      := gcc
CFLAGS  := -Wall -Wextra -std=c11
DBGFLAGS:= -g -O0 -Wall -Wextra -std=c11
BINDIR  := bin
SRCDIR  := src

TARGETS := $(BINDIR)/type1 \
           $(BINDIR)/type2 \
           $(BINDIR)/type3 \
           $(BINDIR)/type4 \
           $(BINDIR)/process_approach \
           $(BINDIR)/process_approach_safe

.PHONY: all debug run test_reorder clean

all: $(BINDIR) $(TARGETS)

$(BINDIR):
	mkdir -p $(BINDIR)

$(BINDIR)/%: $(SRCDIR)/%.c | $(BINDIR)
	$(CC) $(CFLAGS) $< -o $@

debug: CFLAGS := $(DBGFLAGS)
debug: clean all

run: all
	@echo "=== Lab 5: Type 1 ===" && ./$(BINDIR)/type1
	@echo "=== Lab 5: Type 2 ===" && ./$(BINDIR)/type2
	@echo "=== Lab 5: Type 3 ===" && ./$(BINDIR)/type3
	@echo "=== Lab 5: Type 4 ===" && ./$(BINDIR)/type4
	@echo "=== Lab 6: process_approach ===" && ./$(BINDIR)/process_approach
	@echo "=== Lab 6 (Safe): process_approach_safe ===" && ./$(BINDIR)/process_approach_safe

test_reorder: $(BINDIR)/process_approach
	@for i in $$(seq 1 10); do \
		echo "--- Run $$i ---"; \
		./$(BINDIR)/process_approach; \
	done

clean:
	rm -rf $(BINDIR)
