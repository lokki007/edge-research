# EdgeResearch run Makefile
#
# The four core commands. If any of these can't be trusted to write a
# results.tsv row, the loop isn't done.

PYTHON ?= python
RUN    ?= runs/$(NAME)
ART    ?= $(RUN)/baseline
HARNESS ?= $(PYTHON) harness.py

.PHONY: baseline mutate eval diff ledger help

help:
	@echo "make NAME=<run-name> baseline|mutate|eval|diff|ledger"

baseline:
	@if [ -z "$(NAME)" ]; then echo "NAME=<run-name> required"; exit 1; fi
	$(HARNESS) --artifact $(ART) --kind current-real --output $(RUN)/results.tsv --row 0

mutate:
	@if [ -z "$(NAME)" ]; then echo "NAME=<run-name> required"; exit 1; fi
	@echo "Edit $(RUN)/candidate/ — one bounded surface — then run 'make eval NAME=$(NAME)'"

eval:
	@if [ -z "$(NAME)" ]; then echo "NAME=<run-name> required"; exit 1; fi
	$(HARNESS) --artifact $(RUN)/candidate --kind mutation --output $(RUN)/results.tsv --row auto

diff:
	@if [ -z "$(NAME)" ]; then echo "NAME=<run-name> required"; exit 1; fi
	$(PYTHON) scripts/diff_rows.py --tsv $(RUN)/results.tsv --last-two

ledger:
	@cat $(RUN)/results.tsv | column -t -s $$'\t'