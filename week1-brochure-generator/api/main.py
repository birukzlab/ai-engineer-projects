# api/main.py

from fastapi import FastAPI, HTTPException
from brochure_generator.models import BrochureRequest, BrochureResponse
from brochure_generator.brochure_service import generate_brochure

app = FastAPI(title="Brochure Generator API")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/generate-brochure", response_model=BrochureResponse)
def generate_brochure_endpoint(payload: BrochureRequest):
    try:
        brochure = generate_brochure(
            company_name=payload.company_name,
            url=str(payload.url),
        )
        return BrochureResponse(brochure_markdown=brochure)
    except Exception as e:
        # In real life, log the exception
        raise HTTPException(status_code=500, detail=str(e))
