from fastapi import FastAPI, HTTPException
from backend2.graph import build_graph

app = FastAPI()
graph = build_graph()

@app.get("/")
def home():
    return {"message": "Talent Scout AI (Gemini + LangChain + LangGraph) 🚀"}

@app.post("/process")
def process(data: dict):
    jd_text = data.get("jd_text")
    if not jd_text or not str(jd_text).strip():
        raise HTTPException(status_code=400, detail="Missing or empty 'jd_text' field in request body.")

    try:
        result = graph.invoke({
            "jd_text": jd_text,
            "parsed_jd": {},
            "results": []
        })
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Processing failed: {exc}"
        ) from exc

    return {
        "top_candidates": result.get("results", [])[:5]
    }