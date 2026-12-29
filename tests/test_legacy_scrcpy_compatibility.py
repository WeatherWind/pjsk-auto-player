"""Regression tests for the legacy scrcpy PPM compatibility path."""

from types import SimpleNamespace
from unittest.mock import Mock

from scrcpy_controller import ScrcpyController


def _controller():
    controller = object.__new__(ScrcpyController)
    controller.executable = "scrcpy"
    controller.cfg = {"max_fps": 60, "bit_rate": 8_000_000, "scale": 0.5}
    controller._running = False
    return controller


def test_legacy_scrcpy_detects_missing_ppm_option(monkeypatch):
    monkeypatch.setattr(
        "scrcpy_controller.subprocess.run",
        lambda *args, **kwargs: SimpleNamespace(
            returncode=0,
            stdout="scrcpy 5.2\\nOptions: --record --v4l2-sink",
            stderr="",
        ),
    )

    assert _controller()._supports_ppm_output() is False


def test_legacy_scrcpy_detects_ppm_option(monkeypatch):
    monkeypatch.setattr(
        "scrcpy_controller.subprocess.run",
        lambda *args, **kwargs: SimpleNamespace(
            returncode=0,
            stdout="Options: --output-format=ppm",
            stderr="",
        ),
    )

    assert _controller()._supports_ppm_output() is True


def test_legacy_scrcpy_does_not_spawn_unsupported_ppm_process(monkeypatch):
    controller = _controller()
    monkeypatch.setattr(controller, "_supports_ppm_output", lambda: False)
    popen = Mock()
    monkeypatch.setattr("scrcpy_controller.subprocess.Popen", popen)

    assert controller.start() is False
    popen.assert_not_called()
