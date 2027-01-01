.PHONY: help validate inventory test compile render-dry

help:
	@echo "Available targets: validate, test, compile"

validate:
	python scripts/validate_project.py

inventory:
	python scripts/check_concept_inventory.py

test:
	python -m pytest

compile:
	python -m compileall -q chapters scripts

render-dry:
	python scripts/render_all_animations.py --dry-run

