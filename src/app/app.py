from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.controller import router as mongo_db
from app.controllers.update_controller import router as update_router
from app.controllers.delete_controller import router as delete_router
from app.controllers.filters_controller import router as filter_router
from app.controllers.db_controller import router as db_router

app = FastAPI(
    title="UNQ-DB2",
    description="",
)


app.include_router(db_router)
app.include_router(update_router)
app.include_router(delete_router)
app.include_router(filter_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok"}

