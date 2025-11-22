from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "python-mock-service ok"}
