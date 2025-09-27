from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import JSONResponse
import trafilatura

app = FastAPI(title="Trafilatura Microservice")

@app.get("/extract")
def extract(url: str = Query(..., description="URL to extract content from")):
    try:
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            raise HTTPException(status_code=400, detail="Unable to fetch URL")
        result = trafilatura.extract(downloaded, include_metadata=True, output_format='json')
        return JSONResponse(content=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))