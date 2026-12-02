# -*- coding: UTF-8 -*-

'''
Module
    test_ilogger.py
Info
    Unit tests for ILogger protocol interface using unittest.
'''

from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from ats_utilities.logger.ilogger import ILogger


class ConcreteLogger:
    '''Mock implementation of ILogger protocol for testing purposes.'''

    def __init__(self, bundle: object = None) -> None:
        self._bundle = bundle or {}
        self._level = "INFO"
        self._log_file = None
        self._stdout_enabled = False
        self._buffering = True
        self._logs: list[tuple[str, str]] = []

    def get_bundle(self) -> object:
        return self._bundle

    def update_bundle(self, bundle: object) -> bool:
        if isinstance(bundle, dict):
            self._bundle = bundle
            return True
        return False

    def configure_output(
        self,
        *,
        log_file: str | None = None,
        use_stdout: bool = False,
        level: str | None = None,
        stop_buffering: bool = False
    ) -> bool:
        if level is not None:
            self._level = level
        if log_file is not None:
            if not log_file:
                return False
            self._log_file = log_file
        if use_stdout:
            self._stdout_enabled = True
        if stop_buffering:
            self._buffering = False
        return True

    def write_log(self, level: str, message: str) -> None:
        self._logs.append((level, message))

    def __str__(self) -> str:
        return "ConcreteLogger"


class IncompleteLogger:
    '''Class that lacks most of the ILogger protocol methods.'''

    def get_bundle(self) -> object:
        return {}


class TestILogger(unittest.TestCase):
    '''Test suite for ILogger protocol using unittest framework.'''

    def setUp(self) -> None:
        '''Prepares test environment and instance before each test.'''
        self.mock_bundle = {"env": "production", "log_dir": "/var/log"}
        self.logger = ConcreteLogger(bundle=self.mock_bundle)

    def test_protocol_conformance(self) -> None:
        '''Tests if class with all methods passes runtime_checkable check.'''
        self.assertTrue(isinstance(self.logger, ILogger))

    def test_protocol_non_conformance(self) -> None:
        '''Tests if incomplete class fails isinstance check.'''
        incomplete = IncompleteLogger()
        self.assertFalse(isinstance(incomplete, ILogger))

    def test_get_bundle(self) -> None:
        '''Tests get_bundle method.'''
        self.assertEqual(self.logger.get_bundle(), self.mock_bundle)

    def test_update_bundle(self) -> None:
        '''Tests update_bundle method with valid and invalid input.'''
        new_bundle = {"env": "staging", "log_dir": "/tmp"}
        self.assertTrue(self.logger.update_bundle(new_bundle))
        self.assertEqual(self.logger.get_bundle(), new_bundle)

        self.assertFalse(self.logger.update_bundle("invalid_bundle"))

    def test_configure_output(self) -> None:
        '''Tests configure_output method.'''
        self.assertTrue(self.logger.configure_output(level="DEBUG", log_file="app.log", use_stdout=True, stop_buffering=True))
        self.assertEqual(self.logger._level, "DEBUG")
        self.assertEqual(self.logger._log_file, "app.log")
        self.assertTrue(self.logger._stdout_enabled)
        self.assertFalse(self.logger._buffering)
        self.assertFalse(self.logger.configure_output(log_file=""))

    def test_write_log(self) -> None:
        '''Tests write_log method.'''
        self.logger.write_log("ERROR", "Connection failure")
        self.assertIn(("ERROR", "Connection failure"), self.logger._logs)

    def test_string_representation(self) -> None:
        '''Tests __str__ method.'''
        self.assertEqual(str(self.logger), "ConcreteLogger")


if __name__ == '__main__':
    unittest.main()
