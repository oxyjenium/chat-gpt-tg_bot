from src.handlers.admin.admin import router as router_admin
from src.handlers.admin.stats import router as router_stats
from src.handlers.admin.mailing import router as router_mailing

from src.handlers.chat import router as router_chat
from src.handlers.start import router as router_start



routers = [
    router_admin,
    router_stats,
    router_mailing,
    router_start,
    router_chat,
]
