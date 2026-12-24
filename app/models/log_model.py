from sqlalchemy import (
    DateTime,
    ForeignKey,
    String,
    SmallInteger,
    UniqueConstraint,
    CheckConstraint,
)
from datetime import datetime
from sqlalchemy.ext.mutable import MutableDict
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import INET, JSONB
from app.core.database import Base
from typing import Optional
from app.core.enums import LogSource


class Organisation(Base):
    __tablename__ = "organisations"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    user: Mapped[list["User"]] = relationship(
        back_populates="organisation",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise",
    )
    logevent: Mapped[list["LogEvent"]] = relationship(
        back_populates="organisation",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise",
    )


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    organisation_id: Mapped[int] = mapped_column(
        ForeignKey("organisations.id", ondelete="CASCADE")
    )
    organisation: Mapped["Organisation"] = relationship(
        back_populates="user", lazy="raise"
    )
    email: Mapped[str] = mapped_column(String(128), index=True)

    __table_args__ = (
        UniqueConstraint(
            "organisation_id", "email", name="uq_users_organisation_id_email"
        ),
    )


class LogEvent(Base):
    __tablename__ = "log_events"

    id: Mapped[int] = mapped_column(primary_key=True)
    organisation_id: Mapped[int] = mapped_column(
        ForeignKey("organisations.id", ondelete="CASCADE")
    )
    organisation: Mapped["Organisation"] = relationship(
        back_populates="logevent", lazy="raise"
    )
    event_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    source: Mapped[LogSource]
    level: Mapped[str] = mapped_column(String(16), index=True)

    ip: Mapped[str] = mapped_column(INET)
    http_method: Mapped[Optional[str]] = mapped_column(String(10))
    request_path: Mapped[Optional[str]] = mapped_column(String(2048))
    status_code: Mapped[Optional[int]] = mapped_column(SmallInteger)

    original_string: Mapped[str]
    raw_message: Mapped[Optional[str]]

    meta: Mapped[dict] = mapped_column(
        MutableDict.as_mutable(JSONB), default=dict, server_default="{}"
    )

    __table_args__ = (
        CheckConstraint(
            "level IN ('DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL')",
            name="ck_log_events_level",
        ),
    )
