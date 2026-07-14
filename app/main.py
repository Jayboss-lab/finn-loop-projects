"""Application entry point."""

from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")
def hello() -> dict[str, str]:
    """Return a Hello World greeting."""
    return {"message": "Hello World"}
