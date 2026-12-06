from flask import session
from models import Subject


def get_current_user_id():
    return session.get("user_id")


def get_user_subject(subject_id, user_id):
    return Subject.query.filter_by(
        id=subject_id,
        user_id=user_id
    ).first()
