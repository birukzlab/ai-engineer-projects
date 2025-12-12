# brochure_generator/models.py

from pydantic import BaseModel, HttpUrl

class BrochureRequest(BaseModel):
    company_name: str
    url: HttpUrl

class BrochureResponse(BaseModel):
    brochure_markdown: str
