"""Compatibility tests for the legacy scrcpy PPM capture backend."""

from types import SimpleNamespace
from unittest.mock import Mock

from controller.scrcpy import ScrcpyController


def test_scrcpy_help_without_ppm_flag_is_not_supported(monkeypatch):
    monkeypatch.setattr(
        "controller.scrcpy.subprocess.run",
        lambda *args, **kwargs: SimpleNamespace(
            returncode=0,
            stdout="scrcpy 5.2\\nOptions: --record --v4l2-sink",
            stderr="",
        ),
    )
    controller = object.__new__(ScrcpyController)
    controller.executable = "scrcpy"

    assert controller._supports_ppm_output() is False


def test_scrcpy_help_with_ppm_flag_is_supported(monkeypatch):
    monkeypatch.setattr(
        "controller.scrcpy.subprocess.run",
        lambda *args, **kwargs: SimpleNamespace(
            returncode=0,
            stdout="Options: --output-format=ppm",
            stderr="",
        ),
    )
    controller = object.__new__(ScrcpyController)
    controller.executable = "scrcpy"

    assert controller._supports_ppm_output() is True


def test_unsupported_ppm_skips_scrcpy_process(monkeypatch):
    controller = object.__new__(ScrcpyController)
    controller.executable = "scrcpy"
    controller._supports_ppm_output = lambda: False
    popen = Mock()
    monkeypatch.setattr("controller.scrcpy.subprocess.Popen", popen)

    assert controller._start_scrcpy() is False
    popen.assert_not_called()
