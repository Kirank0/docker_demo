from fastapi import FastAPI, HTTPException, Response

app = FastAPI(title="My API", version="1.0.0")


@app.get("/")
def root():
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
def health():
    return {"message": "OK"}


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)