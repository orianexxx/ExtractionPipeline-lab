"""
SQLAlchemy models for the extraction pipeline.
"""

from sqlalchemy import BigInteger, Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

Base = declarative_base()


class InstaContent(Base):
    """
    SQLAlchemy model for Instagram content data.
    Maps to the public.insta_content table.
    """

    __tablename__ = "insta_content"
    __table_args__ = {"schema": "public"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    platform = Column(String(50), nullable=False)
    code = Column(String(255), nullable=False, unique=True)
    is_extracted = Column(Boolean, default=False, nullable=False)
    is_embedded = Column(Boolean, default=False, nullable=False)
    content_type = Column(String(50))
    caption = Column(Text)
    media_url = Column(String(512))
    thumbnail_url = Column(String(512))
    post_url = Column(String(512))
    author_username = Column(String(100))
    author_id = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    extracted_at = Column(DateTime(timezone=True))
    embedded_at = Column(DateTime(timezone=True))

    # Relationship to extraction errors
    extraction_errors = relationship("ExtractionError", back_populates="insta_content")

    def __repr__(self):
        return f"<InstaContent(id={self.id}, platform='{self.platform}', code='{self.code}', is_extracted={self.is_extracted}, is_embedded={self.is_embedded})>"


class ExtractionError(Base):
    """
    SQLAlchemy model for tracking extraction failures.
    Maps to the public.extraction_errors table.
    """

    __tablename__ = "extraction_errors"
    __table_args__ = {"schema": "public"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    insta_content_id = Column(Integer, ForeignKey("public.insta_content.id"), nullable=False)
    error_type = Column(String(100), nullable=False)
    error_message = Column(Text, nullable=False)
    error_details = Column(Text)
    occurred_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship to insta_content
    insta_content = relationship("InstaContent", back_populates="extraction_errors")

    def __repr__(self):
        return f"<ExtractionError(id={self.id}, insta_content_id={self.insta_content_id}, error_type='{self.error_type}')>"


class ExtractionCheckpoint(Base):
    """
    SQLAlchemy model for tracking extraction progress.
    Maps to the public.extraction_checkpoint table.
    """

    __tablename__ = "extraction_checkpoint"
    __table_args__ = {"schema": "public"}

    id = Column(BigInteger, primary_key=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<ExtractionCheckpoint(id={self.id}, updated_at={self.updated_at})>"
