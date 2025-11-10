from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from sqlmodel import SQLModel, create_engine, text

if TYPE_CHECKING:
    from sqlalchemy import Engine

mod_logger = logging.getLogger(__name__)

g_engine: Engine = cast("Engine", None)

def get_engine() -> Engine:
    return g_engine

def set_engine(engine: Engine) -> None:
    global g_engine

    g_engine = engine

def setup_database(db_url: str) -> Engine:
    mod_logger.info(f"db_url {db_url}")

    if db_url.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
        engine = create_engine(db_url, echo=False, connect_args=connect_args)
        with engine.connect() as connection:
            connection.execute(text("PRAGMA foreign_keys=ON"))
    else:
        engine = create_engine(db_url)

    SQLModel.metadata.create_all(engine)

    return engine
