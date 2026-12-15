
"""Structured JSON logging for StudyFlow."""

import json
import logging
import sys
import traceback
from datetime import datetime, timezone

from flask import has_request_context, request


class JSONFormatter(logging.Formatter):
    """Format log records as JSON."""

    def format(self, record):
        log_data = {
            "timestamp": datetime.fromtimestamp(
                record.created, timezone.utc
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage()
        }

        if has_request_context():
            log_data["method"] = request.method
            log_data["url"] = (
                request.url_rule.rule
                if request.url_rule
                else "<unmatched>"
            )
            log_data["ip"] = request.remote_addr

        if hasattr(record, "status_code"):
            log_data["status_code"] = record.status_code

        if hasattr(record, "duration_ms"):
            log_data["duration_ms"] = record.duration_ms

        if record.exc_info:
            log_data["message"] = "Unhandled application error"
            log_data["exception_type"] = record.exc_info[0].__name__

            log_data["stack_trace"] = [
                {
                    "file": frame.filename,
                    "line": frame.lineno,
                    "function": frame.name
                }
                for frame in traceback.extract_tb(record.exc_info[2])
            ]

        return json.dumps(log_data, ensure_ascii=False)


def configure_logging(app):
    """Configure application logging."""

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JSONFormatter())

    app.logger.handlers.clear()
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)
    app.logger.propagate = False
