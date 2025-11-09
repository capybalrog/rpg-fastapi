from app.services.bad_words_filter import replace_bad_words
from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class BaseModel(Base):
    """Базовый класс для всех моделей."""

    __abstract__ = True

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def clean_fields(self):
        """Очистка текстовых полей от плохих слов"""
        for column in self.__table__.columns:
            if isinstance(column.type, String):
                value = getattr(self, column.name)
                if value and isinstance(value, str):
                    setattr(self, column.name, replace_bad_words(value))

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.clean_fields()
