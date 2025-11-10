from datetime import datetime
from enum import StrEnum

from sqlalchemy import Text
from sqlmodel import Field, SQLModel


class DemoJobReq(SQLModel):
    job_name: str
    description: str = ""

class DemoJobStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    STOPPING = "stopping"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    ABORTED = "aborted"
    CANCELLED = "cancelled"

class DemoJobBase(DemoJobReq):
    status: DemoJobStatus
    start_time: datetime
    end_time: datetime | None = None
    end_ok: bool = False
    result_ok: bool = False
    result_all: str = Field(sa_type=Text, default="")
    result_detail: str = Field(sa_type=Text, default="")

class DemoJob(DemoJobBase, table=True):
    __tablename__ = "demo_job"

    id: int | None = Field(default=None, primary_key=True)

    @property
    def job_key(self):
        return f"{self.id}:{self.job_name}"
