import logging

import uvicorn
from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from hpyhrtbase import hpyhrt_context
from hpyhrtbase.utils import TimeUtil
from pydantic import BaseModel

from studypy.app.study_app import study_app_setup
from studypy.controller import (
    demo_job_controller,
)
from studypy.utils import ContextUtil

mod_logger = logging.getLogger(__name__)


class RestAppConfig(BaseModel):
    http_server_port: int = 5000


def rest_app_setup() -> FastAPI:
    app = FastAPI()

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    base_router = APIRouter(prefix="/studypy-api")
    base_router.include_router(demo_job_controller.router)

    app.include_router(base_router)

    return app


def rest_app_config_setup() -> RestAppConfig:
    config_inst = hpyhrt_context.get_config_inst()

    if not hasattr(config_inst, "rest_app_config"):
        cfg_dict = {}
    else:
        cfg_dict = config_inst.rest_app_config.as_dict()

    rest_app_config = RestAppConfig(**cfg_dict)

    return rest_app_config


def debug_main():
    _ = ContextUtil.get_user_quality_service()

    with TimeUtil.timeit() as ns:
        pass
    duration = ns.duration

    mod_logger.debug(f"Leave duration {duration:.3}")


def norm_main(cfg_file: str = "configs/studypy.conf") -> None:
    study_app_setup(cfg_file)

    rest_app_config = rest_app_config_setup()

    app = rest_app_setup()

    if False:
        debug_main()
    else:
        uvicorn.run(app, host="0.0.0.0", port=rest_app_config.http_server_port)


if __name__ == "__main__":
    norm_main()
