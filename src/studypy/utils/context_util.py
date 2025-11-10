from __future__ import annotations

from typing import TYPE_CHECKING

from hpyhrtbase import hpyhrt_context

if TYPE_CHECKING:
    from studypy.service import DemoJobService


class ContextUtil:
    @staticmethod
    def get_demo_job_service() -> DemoJobService:
        global_context = hpyhrt_context.get_global_context()
        return global_context.demo_job_service
