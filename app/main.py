import logging


from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


from app.routers import auth_router, punch_router, leave_router
from app.core.setup_logging import setup_logging
from app.core.config import settings
from app.core.exceptions import AppError
from app.database.user import UserRepository

logger = logging.getLogger(__name__)
setup_logging(level=settings.log_level)


def handle_error(request: Request, exc: AppError):
    return JSONResponse(status_code=exc.status_code, content={"status_code":exc.status_code,"message": exc.message})


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting App..")
    UserRepository().ensure_indexes()
    yield

    logger.info("Stopping App..")


app = FastAPI(lifespan=lifespan, exception_handlers={AppError: handle_error})


@app.get("/health", status_code=200)
def health_check() -> None:
    return {"Status": "Ok"}


app.include_router(punch_router.router)
app.include_router(leave_router.router)
app.include_router(auth_router.router)
