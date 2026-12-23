import json
import logging

from config.logging import JsonFormatter, clear_log_context, set_log_context


def _format_record(record: logging.LogRecord) -> dict:
    return json.loads(JsonFormatter().format(record))


def test_json_formatter_basic_fields() -> None:
    record = logging.LogRecord(
        name="test.logger",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="hello",
        args=(),
        exc_info=None,
    )
    payload = _format_record(record)
    assert payload["level"] == "INFO"
    assert payload["logger"] == "test.logger"
    assert payload["message"] == "hello"
    assert "time" in payload


def test_json_formatter_includes_context() -> None:
    clear_log_context()
    set_log_context(user_id="u1", session_id="s1", thread_id="t1", trace_id="tr1")
    try:
        record = logging.LogRecord(
            name="test.logger",
            level=logging.INFO,
            pathname=__file__,
            lineno=1,
            msg="with context",
            args=(),
            exc_info=None,
        )
        payload = _format_record(record)
        assert payload["user_id"] == "u1"
        assert payload["session_id"] == "s1"
        assert payload["thread_id"] == "t1"
        assert payload["trace_id"] == "tr1"
    finally:
        clear_log_context()


def test_json_formatter_omits_unset_context() -> None:
    clear_log_context()
    record = logging.LogRecord(
        name="test.logger",
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="no context",
        args=(),
        exc_info=None,
    )
    payload = _format_record(record)
    assert "user_id" not in payload
    assert "session_id" not in payload
    assert "thread_id" not in payload
    assert "trace_id" not in payload
