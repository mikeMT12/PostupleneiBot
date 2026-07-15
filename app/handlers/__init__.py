from app.handlers.start import router as start_router
from app.handlers.menu import router as menu_router
from app.handlers.registration import router as registration_router
from app.handlers.status import router as status_router
from app.handlers.check import router as check_router
from app.handlers.view import router as view_router
from app.handlers.profile import router as profile_router


routers = [
    start_router,
    registration_router,
    profile_router,
    check_router,
    status_router,
    view_router,
    menu_router,
]