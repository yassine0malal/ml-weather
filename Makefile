.PHONY: train-temp train-rain run test

train-temp:
	python -m src.temperature.train

train-rain:
	python -m src.rain.train

run:
	uvicorn src.api.main:app --reload

test:
	python -m pytest tests/ -v -p no:pytest_ethereum
