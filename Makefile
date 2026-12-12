.PHONY: test run install

install:
	pip install -e .

test:
	PYTHONPATH=src python -m unittest discover -s tests -v

run:
	python -m counter_strike_2_external --list
# hhsq-e0b0
# emycfv
