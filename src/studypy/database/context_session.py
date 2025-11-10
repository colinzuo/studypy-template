from __future__ import annotations

import contextvars
from collections.abc import Generator
from contextlib import contextmanager
from typing import TYPE_CHECKING

from sqlmodel import Session

if TYPE_CHECKING:
    from sqlalchemy import Engine

_db_session_ctx: contextvars.ContextVar[Session | None] = contextvars.ContextVar(
    "_db_session_ctx", default=None
)

@contextmanager
def db_session(engine: Engine) -> Generator[Session, None, None]:
    existing_session = _db_session_ctx.get()

    if existing_session is not None:
        yield existing_session
        return

    with Session(engine) as new_session:
        token = _db_session_ctx.set(new_session)
        try:
            yield new_session
        finally:
            _db_session_ctx.reset(token)
