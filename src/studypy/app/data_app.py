import logging

from hpyhrtbase import hpyhrt_context
from pydantic import BaseModel

import studypy.model.po  # noqa: F401
from studypy.database import set_engine, setup_database
from studypy.service import DemoJobService

mod_logger = logging.getLogger(__name__)


class DataAppConfig(BaseModel):
    enable_demo_job_fix_status: bool = True


def data_app_config_setup() -> DataAppConfig:
    config_inst = hpyhrt_context.get_config_inst()

    if not hasattr(config_inst, "data_app_config"):
        cfg_dict = {}
    else:
        cfg_dict = config_inst.data_app_config.as_dict()

    data_app_config = DataAppConfig(**cfg_dict)

    return data_app_config


def data_app_setup() -> None:
    data_app_config = data_app_config_setup()

    global_context = hpyhrt_context.get_global_context()

    config_inst = hpyhrt_context.get_config_inst()

    if not hasattr(config_inst, "db_url"):
        raise Exception("db_url not set")

    engine = setup_database(config_inst.db_url)
    set_engine(engine)

    demo_job_service = DemoJobService()

    global_context.demo_job_service = demo_job_service

    if data_app_config.enable_demo_job_fix_status:
        demo_job_fix_num = demo_job_service.demo_job_fix_status()

        mod_logger.info(f"demo_job_fix_num {demo_job_fix_num}")
