from pydantic import BaseModel


class DeleteInfo(BaseModel):
    deleted: int
    name: str | None = None
    id: int | None = None
