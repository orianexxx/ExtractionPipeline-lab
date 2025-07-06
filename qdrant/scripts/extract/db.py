"""
Connect to OrianeAdmin database and extract insta_content table and proceed with the extraction pipeline
"""

import os
from contextlib import contextmanager
from datetime import datetime
from typing import List, Optional

from models import Base, ExtractionCheckpoint, ExtractionError, InstaContent
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func

engine = create_engine(os.getenv("ORIANE_ADMIN_DB_URL"))
Session = sessionmaker(bind=engine)


@contextmanager
def DbSession():
    """
    Context manager for database sessions.
    Automatically handles session lifecycle and rollback on exceptions.
    """
    session = Session()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def next_batch(size: int = 1000, last_id: Optional[int] = None) -> List[InstaContent]:
    """
    Fetch the next batch of InstaContent records that need to be extracted.

    Args:
        size: Number of records to fetch (default: 1000)
        last_id: ID of the last processed record for pagination (default: None)

    Returns:
        List of InstaContent objects that need extraction
    """
    with DbSession() as session:
        query = (
            session.query(InstaContent)
            .from_statement(
                text(
                    """
            SELECT * FROM public.insta_content
            WHERE is_extracted = false
            AND (:last_id IS NULL OR id > :last_id)
            ORDER BY id ASC
            LIMIT :size
            """
                )
            )
            .params(last_id=last_id, size=size)
        )

        return query.all()


def mark_extracted(id_list: List[int]) -> None:
    """
    Mark the specified InstaContent records as extracted.

    Args:
        id_list: List of InstaContent IDs to mark as extracted
    """
    if not id_list:
        return

    with DbSession() as session:
        session.execute(
            text(
                """
            UPDATE public.insta_content
            SET is_extracted = true, extracted_at = :extracted_at
            WHERE id = ANY(:id_list)
            """
            ),
            {"id_list": id_list, "extracted_at": datetime.utcnow()},
        )


def mark_embedded(id_list: List[int]) -> None:
    """
    Mark the specified InstaContent records as embedded.

    Args:
        id_list: List of InstaContent IDs to mark as embedded
    """
    if not id_list:
        return

    with DbSession() as session:
        session.execute(
            text(
                """
            UPDATE public.insta_content
            SET is_embedded = true, embedded_at = :embedded_at
            WHERE id = ANY(:id_list)
            """
            ),
            {"id_list": id_list, "embedded_at": datetime.utcnow()},
        )


def get_checkpoint() -> Optional[int]:
    """
    Get the last processed ID from the checkpoint table.

    Returns:
        The last processed ID, or None if no checkpoint exists
    """
    with DbSession() as session:
        checkpoint = session.query(ExtractionCheckpoint).first()
        return checkpoint.id if checkpoint else None


def update_checkpoint(last_processed_id: int) -> None:
    """
    Update the checkpoint with the last processed ID.

    Args:
        last_processed_id: The ID of the last successfully processed record
    """
    with DbSession() as session:
        checkpoint = session.query(ExtractionCheckpoint).first()
        if checkpoint:
            checkpoint.id = last_processed_id
            checkpoint.updated_at = datetime.utcnow()
        else:
            checkpoint = ExtractionCheckpoint(id=last_processed_id)
            session.add(checkpoint)


def extract_insta_content():
    """
    Legacy function for backward compatibility.
    Extract all insta_content records.
    """
    with DbSession() as session:
        insta_content = (
            session.query(InstaContent)
            .from_statement(text("SELECT * FROM public.insta_content"))
            .all()
        )
        return insta_content


if __name__ == "__main__":
    extract_insta_content()
