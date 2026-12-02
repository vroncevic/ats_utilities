# -*- coding: UTF-8 -*-

from logging import DEBUG, INFO, Logger
from unittest import TestCase, main
from unittest.mock import Mock

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.logger.underlying.engine import LoggerAdapter
from ats_utilities.logger.underlying.iunderlying import IUnderlyingLogger


class TestLoggerAdapter(TestCase):
    '''Unit tests covering all behaviors and edge cases for LoggerAdapter.'''

    def setUp(self) -> None:
        '''Set up standard mock for logger instance.'''
        self.mock_logger = Mock(spec=Logger)

    def test_initialization_success(self) -> None:
        '''Test initializing LoggerAdapter with valid arguments.'''
        adapter = LoggerAdapter(self.mock_logger)
        self.assertEqual(adapter._logger, self.mock_logger)

    def test_initialization_none_logger(self) -> None:
        '''Test initialization raises ATSValueError when logger is None.'''
        with self.assertRaises(ATSValueError):
            LoggerAdapter(None)  # type: ignore

    def test_initialization_invalid_logger_type(self) -> None:
        '''Test initialization raises ATSTypeError when logger is not standard Logger.'''
        with self.assertRaises(ATSTypeError):
            LoggerAdapter('not_a_logger')  # type: ignore

    def test_log_delegation(self) -> None:
        '''Test delegating log calls to the underlying logger instance.'''
        adapter = LoggerAdapter(self.mock_logger)
        adapter.log(INFO, 'Test log message')

        self.mock_logger.log.assert_called_once_with(INFO, 'Test log message')

    def test_set_level_delegation(self) -> None:
        '''Test delegating set_level calls to the underlying logger instance.'''
        adapter = LoggerAdapter(self.mock_logger)
        adapter.set_level(DEBUG)

        self.mock_logger.setLevel.assert_called_once_with(DEBUG)

    def test_has_handlers_delegation(self) -> None:
        '''Test delegating has_handlers calls to the underlying logger instance.'''
        self.mock_logger.hasHandlers.return_value = True
        adapter = LoggerAdapter(self.mock_logger)

        self.assertTrue(adapter.has_handlers())
        self.mock_logger.hasHandlers.assert_called_once()

    def test_protocol_conformance(self) -> None:
        '''Test if LoggerAdapter conforms to the IUnderlyingLogger protocol interface.'''
        adapter = LoggerAdapter(self.mock_logger)
        self.assertIsInstance(adapter, IUnderlyingLogger)

    def test_string_representation(self) -> None:
        '''Test __str__ output representation calls reflection helper correctly.'''
        adapter = LoggerAdapter(self.mock_logger)
        result = str(adapter)

        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)


if __name__ == '__main__':
    main()
