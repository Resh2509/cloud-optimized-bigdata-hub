from fastapi import FastAPI

from api.routers import revenue

app = FastAPI(
    title="Cloud Optimized Big Data Hub API",
    version="1.0.0"
)

app.include_router(
    revenue.router,
    prefix="/revenue",
    tags=["Revenue"]
)


@app.get("/")

def home():

    return {
        "project": "Cloud Optimized Big Data Hub",
        "status": "Running"
    }