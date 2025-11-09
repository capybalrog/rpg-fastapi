import fastapi_swagger_dark as fsd
from app.api.v1.endpoints import characters, dice
from app.core.magic_strings import BASE_TEXTS
from fastapi import APIRouter, FastAPI

app = FastAPI(
    title=BASE_TEXTS["app_title"],
    version=BASE_TEXTS["app_version"],
    description=BASE_TEXTS["app_description"],
    docs_url=None,
)

app.include_router(dice.router, prefix="/api/v1/dice", tags=["dice"])
app.include_router(characters.router, prefix="/api/v1/characters", tags=["characters"])


# Тёмная тема для свагера
swagger_router = APIRouter()
fsd.install(swagger_router, path="/swagger")
app.include_router(swagger_router)


@app.get("/")
async def root():
    return {
        "version": BASE_TEXTS["app_version"],
        "title": BASE_TEXTS["app_title"],
        "description": BASE_TEXTS["app_description"],
        "message": BASE_TEXTS["root_message"],
        "author": BASE_TEXTS["author"],
    }


@app.get("/api/v1")
async def api_v1():
    """Проверка работоспособности API (телеграм бот)."""
    return {
        "message": BASE_TEXTS["api_is_ok"],
    }
