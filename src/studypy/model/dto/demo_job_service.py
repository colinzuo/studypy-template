
from __future__ import annotations

from typing import Self

from pydantic import BaseModel, computed_field, model_validator

from studypy.model.po import DemoJobBase


class DemoJobPublic(DemoJobBase):
    id: int

    @property
    def job_key(self):
        return f"{self.id}:{self.job_name}"

class DemoJobGetListReq(BaseModel):
    page_size: int = 10
    page_num: int = 1

class DemoJobGetListRsp(BaseModel):
    job_list: list[DemoJobPublic]
    total: int
