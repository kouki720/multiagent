from unittest.mock import MagicMock, patch

from observability.tracing import current_trace_id, trace_context


def test_trace_context_creates_span() -> None:
    fake_lf = MagicMock()
    fake_span = MagicMock()
    fake_lf.start_as_current_observation.return_value.__enter__.return_value = fake_span
    fake_lf.start_as_current_observation.return_value.__exit__.return_value = None

    with patch("observability.tracing.get_langfuse", return_value=fake_lf):
        with trace_context(name="test", user_id="u1") as lf:
            assert lf is fake_lf

    fake_lf.start_as_current_observation.assert_called_once()
    fake_lf.flush.assert_called_once()


def test_current_trace_id_returns_none_on_error() -> None:
    fake_lf = MagicMock()
    fake_lf.get_current_observation_id.side_effect = Exception("boom")

    with patch("observability.tracing.get_langfuse", return_value=fake_lf):
        assert current_trace_id() is None
