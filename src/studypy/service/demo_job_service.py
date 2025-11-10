from __future__ import annotations

import logging
import threading
from datetime import UTC, datetime
from typing import cast

from hpyhrtbase.model import BaseResultErrorType, ErrorInfoException
from hpyhrtbase.utils import StrUtil
from sqlmodel import col, desc, func, select

from studypy.database import db_session, get_engine
from studypy.model.dto import (
    DeleteInfo,
    DemoJobGetListReq,
    DemoJobGetListRsp,
    DemoJobPublic,
)
from studypy.model.po import DemoJob, DemoJobReq, DemoJobStatus

mod_logger = logging.getLogger(__name__)

class DemoJobService:
    def __init__(
        self,
    ) -> None:
        self.lock = threading.Lock()
        self.pending_list: list[DemoJobPublic] = []
        self.active_job: DemoJobPublic | None = None
        self.stop_requested = False

    # region demo job

    def demo_job_active_get_list(self, get_req: DemoJobGetListReq) -> DemoJobGetListRsp:
        target_status = [
            DemoJobStatus.PENDING, DemoJobStatus.RUNNING,
            DemoJobStatus.STOPPING,
        ]
        get_rsp = self._do_demo_job_active_get_list(get_req, target_status)

        return get_rsp

    def demo_job_create(self, req: DemoJobReq) -> DemoJobPublic:
        with db_session(get_engine()) as session:
            demo_job = DemoJob(
                **req.model_dump(),
                status=DemoJobStatus.PENDING,
                start_time=datetime.now(UTC))
            session.add(demo_job)

            session.commit()
            session.refresh(demo_job)
            demo_job_pub = DemoJobPublic.model_validate(demo_job)

            with self.lock:
                if self.active_job is None:
                    demo_job.status = DemoJobStatus.RUNNING
                    session.add(demo_job)
                    session.commit()

                    demo_job_pub.status = DemoJobStatus.RUNNING
                    self.active_job = demo_job_pub
                else:
                    self.pending_list.append(demo_job_pub)

            return demo_job_pub

    def demo_job_delete(self, job_id: int) -> DeleteInfo:
        target_status = [
            DemoJobStatus.SUCCEEDED, DemoJobStatus.FAILED,
            DemoJobStatus.ABORTED, DemoJobStatus.CANCELLED,
        ]

        with db_session(get_engine()) as session:
            sel_job_statement = select(DemoJob) \
                .where(col(DemoJob.status).in_(target_status)) \
                .where(DemoJob.id == job_id)
            exist_job = session.exec(sel_job_statement).first()

            if exist_job is None:
                raise ErrorInfoException.from_enum(BaseResultErrorType.RES_ERR_INVALID, detail=f"invalid job_id {job_id}")

            session.delete(exist_job)
            session.commit()

            delete_info = DeleteInfo(deleted=1, name=exist_job.job_name)

            return delete_info

    def demo_job_finished_get_list(self, get_req: DemoJobGetListReq) -> DemoJobGetListRsp:
        target_status = [
            DemoJobStatus.SUCCEEDED, DemoJobStatus.FAILED,
            DemoJobStatus.ABORTED, DemoJobStatus.CANCELLED,
        ]
        get_rsp = self._do_demo_job_active_get_list(get_req, target_status)

        return get_rsp

    def demo_job_fix_status(self) -> int:
        target_status = [
            DemoJobStatus.PENDING, DemoJobStatus.RUNNING,
            DemoJobStatus.STOPPING,
        ]

        with db_session(get_engine()) as session:
            sel_job_statement= select(DemoJob) \
                .where(col(DemoJob.status).in_(target_status))
            job_list = session.exec(sel_job_statement).all()

            for demo_job in job_list:
                demo_job.status = DemoJobStatus.ABORTED
                session.add(demo_job)

            if job_list:
                session.commit()

            return len(job_list)

    def demo_job_stop(self, job_id: int) -> str:
        with db_session(get_engine()) as session:
            with self.lock:
                if self.active_job is not None:
                    if job_id == self.active_job.id:
                        active_job_name = self.active_job.job_name
                        self._on_demo_job_finished()
                        return active_job_name

                for pending_job in self.pending_list:
                    if job_id == pending_job.id:
                        self.pending_list.remove(pending_job)

                        sel_job_statement = select(DemoJob).where(DemoJob.id == job_id)
                        demo_job = session.exec(sel_job_statement).first()
                        assert demo_job is not None

                        demo_job.status = DemoJobStatus.CANCELLED
                        demo_job.end_time = datetime.now(UTC)
                        session.add(demo_job)
                        session.commit()

                        return pending_job.job_name

        return ""

    def _do_demo_job_active_get_list(self, get_req: DemoJobGetListReq, target_status: list[DemoJobStatus]) -> DemoJobGetListRsp:
        with db_session(get_engine()) as session:
            count_statement = select(func.count()).select_from(DemoJob).where(col(DemoJob.status).in_(target_status))
            total = session.exec(count_statement).one()

            offset = (get_req.page_num - 1) * get_req.page_size
            limit = get_req.page_size
            sel_job_statement= select(DemoJob) \
                .where(col(DemoJob.status).in_(target_status)) \
                .order_by(desc(DemoJob.id)).offset(offset).limit(limit)
            job_list = session.exec(sel_job_statement).all()

            rsp = DemoJobGetListRsp.model_validate({
                "job_list": job_list,
                "total": total,
            })

            return rsp

    def _on_demo_job_finished(self) -> None:
        with db_session(get_engine()) as session:
            assert self.active_job is not None

            sel_job_statement = select(DemoJob).where(DemoJob.id == self.active_job.id)
            demo_job = session.exec(sel_job_statement).first()

            if demo_job:
                demo_job.end_time = datetime.now(UTC)
                demo_job.end_ok = False
                demo_job.result_ok = False

                if self.stop_requested:
                    demo_job.status = DemoJobStatus.CANCELLED
                else:
                    demo_job.status = DemoJobStatus.FAILED

                session.add(demo_job)
                session.commit()

            self.stop_requested = False

            with self.lock:
                self.active_job = None
                if self.pending_list:
                    demo_job_pub = self.pending_list.pop(0)

                    sel_job_statement = select(DemoJob).where(DemoJob.id == demo_job_pub.id)
                    demo_job = session.exec(sel_job_statement).first()

                    assert demo_job is not None

                    demo_job.status = DemoJobStatus.RUNNING
                    session.add(demo_job)
                    session.commit()

                    self.active_job = demo_job_pub

    # endregion
