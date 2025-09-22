from fastapi import FastAPI
app = FastAPI(title="Flowxify API Gateway")
@app.get("/")
def read_root():
    return {"message": "Flowxify API Gateway is running"}
