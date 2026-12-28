import unittest
from unittest.mock import Mock

from adb_controller import ADBController


class ScreencapFallbackTests(unittest.TestCase):
    def test_auto_mode_falls_back_after_scrcpy_and_raw_fail(self):
        controller = object.__new__(ADBController)
        controller._async_running = False
        controller.cfg = {"screencap_method": "auto"}
        controller._screencap_scrcpy = Mock(return_value=None)
        controller._screencap_raw = Mock(return_value=None)
        expected_frame = object()
        controller._screencap_execout = Mock(return_value=expected_frame)
        controller._screencap_file = Mock(return_value=None)

        frame = controller.screencap()

        self.assertIs(frame, expected_frame)
        controller._screencap_scrcpy.assert_called_once_with()
        controller._screencap_raw.assert_called_once_with()
        controller._screencap_execout.assert_called_once_with()
        controller._screencap_file.assert_not_called()
        self.assertEqual(controller.cfg["screencap_method"], "auto")


if __name__ == "__main__":
    unittest.main()
