from aiogram import Router

from . import common, name


def get_router() -> Router:
    router = Router()
    # common ends with a catch-all handler, so it goes last
    router.include_routers(name.build(), common.build())
    return router
