from fastapi import FastAPI
from models import ExtractRequest, ExtractResponse
from service import extract_information

app = FastAPI()

@app.post("/extract", response_model=ExtractResponse)
def extract(request: ExtractRequest):

    result = extract_information(
        text=request.text,
        domain=request.domain
    )

    return result