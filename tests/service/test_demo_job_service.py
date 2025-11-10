import logging
from pathlib import Path

from sqlmodel import Session

from studypy.model.dto import DemoJobGetListReq
from studypy.model.po import DemoJobReq
from studypy.service import DemoJobService

mod_logger = logging.getLogger(__name__)


class TestDemoJobService:

    # region eval job

    def test_demo_job_active_get_list(
        self, demo_job_service: DemoJobService, session: Session
    ):
        mod_logger.debug("Enter")

        get_req = DemoJobGetListReq()
        get_list_rsp = demo_job_service.demo_job_active_get_list(get_req)

        assert get_list_rsp.total >= 0

        mod_logger.debug("Leave")

    def test_demo_job_finished_get_list(
        self, demo_job_service: DemoJobService, session: Session
    ):
        mod_logger.debug("Enter")

        get_req = DemoJobGetListReq()
        get_list_rsp = demo_job_service.demo_job_finished_get_list(get_req)

        assert get_list_rsp.total >= 0

        mod_logger.debug("Leave")

    def test_demo_job_create_ok(
        self, demo_job_service: DemoJobService, session: Session, root_dir: str
    ):
        mod_logger.debug("Enter")

        req = DemoJobReq.model_validate({
            "job_name": "Demo Job Test",
            "description": "Description",
        })

        rsp = demo_job_service.demo_job_create(req)

        assert rsp is not None

        mod_logger.debug("Leave")

    def test_demo_job_delete_ok(
        self, demo_job_service: DemoJobService, session: Session
    ):
        mod_logger.debug("Enter")

        mod_logger.debug("Leave")

    # endregion
