.PHONY: api web test pipeline demo

api:
	cd backend && uvicorn app.main:app --reload

web:
	cd frontend && npm run dev

test:
	cd backend && pytest
	cd pipeline && pytest
	cd frontend && npm test

pipeline:
	cd pipeline && python -m copilot_pipeline.run --data ../data/labeled_feedback.csv --artifacts artifacts

demo:
	docker compose up --build

