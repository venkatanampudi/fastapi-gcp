from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from Docker on GCP 🚀"}

@app.get("/health")
def health():
    return {"status": "ok"}
