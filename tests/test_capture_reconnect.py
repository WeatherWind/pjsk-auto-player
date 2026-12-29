"""Regression tests for CombinedController capture reconnect behavior."""

import threading

from controller.combined import CombinedController


def test_screencap_reconnects_without_reacquiring_lock():
    expected_frame = object()

    class FakeBackend:
        instances = []

        def __init__(self, config):
            self.frame = None if not self.instances else expected_frame
            self.disconnected = False
            self.instances.append(self)

        def connect(self):
            return True

        def screencap(self):
            return self.frame

        def disconnect(self):
            self.disconnected = True
            return True

    first_backend = FakeBackend({})
    controller = object.__new__(CombinedController)
    controller._lock = threading.Lock()
    controller._active_backend = first_backend
    controller._active_name = "scrcpy"
    controller._connected = True
    controller._available_backends = [
        ("adb", FakeBackend, {"description": "test ADB backend"}),
    ]
    controller.config = {}
    controller._last_switch_time = 0.0
    controller._screencap_times = []
    controller._perf_sample_size = 10

    frame = controller.screencap()

    assert frame is expected_frame
    assert first_backend.disconnected is True
    assert controller.active_backend == "adb"
    assert controller.is_connected is True
