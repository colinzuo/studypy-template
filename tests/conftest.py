import os
import shutil
from pathlib import Path

import pytest
from hpyhrtbase import hpyhrt_context, init_app_base

from studypy.app.data_app import data_app_setup
from studypy.database import db_session, get_engine
from studypy.utils import ContextUtil


@pytest.fixture(scope="session")
def root_dir() -> str:
    cur_file_dir = os.path.dirname(__file__)
    return cur_file_dir


@pytest.fixture(scope="session")
def configs_dir(root_dir) -> str:
    target = os.path.join(root_dir, "configs")
    return target


@pytest.fixture
def revert_default_db(root_dir):
    default_path = Path(root_dir + "/data/studypy_default.db")
    target_path = Path(root_dir + "/../proj-data-test/studypy.db")

    if not default_path.exists():
        raise FileNotFoundError(f"file not exist: {default_path}")

    yield

    if True:
        shutil.copy2(default_path, target_path)


@pytest.fixture
def copy_file_db_001(root_dir) -> Path:
    db_001_path = Path(root_dir + "/data/studypy_001.db")
    target_path = Path(root_dir + "/../proj-data-test/studypy.db")

    if not db_001_path.exists():
        raise FileNotFoundError(f"file not exist: {db_001_path}")

    shutil.copy2(db_001_path, target_path)

    return db_001_path


@pytest.fixture
def init_app(configs_dir):
    configs_file = os.path.join(configs_dir, "studypy_test.conf")
    init_app_base.init_app_base(configs_file, check_dir_names=["src", "tests"])
    yield
    init_app_base.reset()
    hpyhrt_context.reset()


@pytest.fixture
def init_data_app_setup(init_app):
    data_app_setup()


@pytest.fixture
def session(init_data_app_setup):
    with db_session(get_engine()) as session:
        return session

@pytest.fixture
def demo_job_service(init_data_app_setup):
    service = ContextUtil.get_demo_job_service()
    return service
