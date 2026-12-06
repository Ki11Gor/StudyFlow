"""Shared helper functions for StudyFlow."""

from flask import session
from models import Subject


def get_current_user_id():
    """Return the current user ID."""
    return session.get("user_id")


def get_user_subject(subject_id, user_id):
    """Return a subject owned by the current user."""
    return Subject.query.filter_by(
        id=subject_id,
        user_id=user_id
    ).first()
