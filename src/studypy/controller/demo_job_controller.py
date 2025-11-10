from enum import Enum

from fastapi import APIRouter
from hpyhrtbase.model import CommonResult
from hpyhrtbase.utils import FuncUtil

from studypy.model.dto import (
    DeleteInfo,
    DemoJobGetListReq,
    DemoJobGetListRsp,
    DemoJobPublic,
)
from studypy.model.po import DemoJobReq
from studypy.utils import ContextUtil

router = APIRouter(prefix="/demo_job")
_model_tags: list[str | Enum] = ["demo_job"]

# region demo_job

@router.post("/demo_job_active_get_list",
             description="Get active demo job list",
             tags=_model_tags)
@FuncUtil.deco_handle_error_info_exception
def demo_job_active_get_list(
    *,
    body: DemoJobGetListReq,
) -> CommonResult[DemoJobGetListRsp]:
    demo_job_service = ContextUtil.get_demo_job_service()

    result = demo_job_service.demo_job_active_get_list(body)

    rsp = CommonResult[DemoJobGetListRsp](data=result)

    return rsp

@router.post("/demo_job_create",
             description="Create demo job",
             tags=_model_tags)
@FuncUtil.deco_handle_error_info_exception
def demo_job_create(
    *,
    body: DemoJobReq,
) -> CommonResult[DemoJobPublic]:
    demo_job_service = ContextUtil.get_demo_job_service()

    result = demo_job_service.demo_job_create(body)

    rsp = CommonResult[DemoJobPublic](data=result)

    return rsp

@router.delete("/demo_jobs/{job_id}",
               description="Delete demo job",
               tags=_model_tags)
@FuncUtil.deco_handle_error_info_exception
def demo_job_delete(
    *,
    job_id: int,
) -> CommonResult[DeleteInfo]:
    demo_job_service = ContextUtil.get_demo_job_service()

    result = demo_job_service.demo_job_delete(job_id)

    rsp = CommonResult[DeleteInfo](data=result)

    return rsp

@router.post("/demo_job_finished_get_list",
             description="Get finished demo job list",
             tags=_model_tags)
@FuncUtil.deco_handle_error_info_exception
def demo_job_finished_get_list(
    *,
    body: DemoJobGetListReq,
) -> CommonResult[DemoJobGetListRsp]:
    demo_job_service = ContextUtil.get_demo_job_service()

    result = demo_job_service.demo_job_finished_get_list(body)

    rsp = CommonResult[DemoJobGetListRsp](data=result)

    return rsp

@router.post("/demo_job_stop/{job_id}",
               description="Stop demo job",
               tags=_model_tags)
@FuncUtil.deco_handle_error_info_exception
def demo_job_stop(
    *,
    job_id: int,
) -> CommonResult[str]:
    demo_job_service = ContextUtil.get_demo_job_service()

    job_name = demo_job_service.demo_job_stop(job_id)

    rsp = CommonResult[str](data=job_name)

    return rsp

# endregion
