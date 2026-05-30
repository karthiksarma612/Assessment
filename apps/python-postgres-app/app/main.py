from fastapi import FastAPI

app = FastAPI(title="postgres-sample")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
