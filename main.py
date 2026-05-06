from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
     return {"message": "FastAPI GitHub Actions Practice 🚀"}

@app.get("/health")
def health():
    return {"status": "healthy"}
