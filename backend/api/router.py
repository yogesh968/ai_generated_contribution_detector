from fastapi import APIRouter
from backend.api.routes import repo_routes, contributor_routes, health_routes

api_router = APIRouter()

api_router.include_router(health_routes.router, tags=["Health"])
api_router.include_router(repo_routes.router, tags=["Repository"])
api_router.include_router(contributor_routes.router, tags=["Contributors"])
