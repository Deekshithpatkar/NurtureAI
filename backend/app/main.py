from fastapi import FastAPI

app = FastAPI(title="NurtureAI")


@app.get("/health")
def health_check():
    return {"status": "ok"}
