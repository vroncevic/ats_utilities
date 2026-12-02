# -*- coding: UTF-8 -*-

'''
Module
    engine_test.py
Copyright
    Copyright (C) 2017 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    ats_utilities is free software: you can redistribute it and/or modify it
    under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    ats_utilities is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Unit tests for LogHandlerManager class.
'''

from __future__ import annotations

from logging import FileHandler, Logger, StreamHandler
from unittest import TestCase, main
from unittest.mock import MagicMock, Mock, patch

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.logger.formatter.iformatter import ILogFormatter
from ats_utilities.logger.handler.engine import LogHandlerManager


class LogHandlerManagerTest(TestCase):
    '''
        Defines class LogHandlerManagerTest with attribute(s) and method(s).
        Tests LogHandlerManager logic.
    '''

    def setUp(self) -> None:
        '''Set up mocks for standard logger and formatter.'''
        self.mock_logger = Mock(spec=Logger)
        self.mock_formatter = Mock(spec=ILogFormatter)
        self.mock_formatter.get_format.return_value = '%(asctime)s - %(message)s'
        self.mock_formatter.get_date_format.return_value = '%Y-%m-%d'

    def test_init_valid(self) -> None:
        '''Tests valid LogHandlerManager initialization.'''
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)
        self.assertIs(manager._logger, self.mock_logger)
        self.assertIs(manager._formatter, self.mock_formatter)

    def test_init_invalid(self) -> None:
        '''Tests invalid LogHandlerManager initialization raises errors.'''
        with self.assertRaises(ATSValueError):
            LogHandlerManager(None, self.mock_formatter)  # type: ignore

        with self.assertRaises(ATSValueError):
            LogHandlerManager(self.mock_logger, None)  # type: ignore

        with self.assertRaises(ATSTypeError):
            LogHandlerManager('not a logger', self.mock_formatter)  # type: ignore

        with self.assertRaises(ATSTypeError):
            LogHandlerManager(self.mock_logger, 'not a formatter')  # type: ignore

    @patch('ats_utilities.logger.handler.engine.FileHandler')
    def test_set_log_file_success(self, mock_file_handler_cls: MagicMock) -> None:
        '''Tests attaching a file handler successfully.'''
        mock_handler = MagicMock()
        mock_file_handler_cls.return_value = mock_handler
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)

        self.assertTrue(manager.set_log_file('test.log'))
        mock_file_handler_cls.assert_called_once_with('test.log')
        self.mock_logger.addHandler.assert_called_once_with(mock_handler)

    @patch('ats_utilities.logger.handler.engine.FileHandler')
    def test_set_log_file_failure(self, mock_file_handler_cls: MagicMock) -> None:
        '''Tests set_log_file returns False on OSError.'''
        mock_file_handler_cls.side_effect = OSError('permission denied')
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)

        self.assertFalse(manager.set_log_file('/restricted/test.log'))
        self.mock_logger.addHandler.assert_not_called()

    @patch('ats_utilities.logger.handler.engine.StreamHandler')
    def test_set_stdout_success(self, mock_stream_handler_cls: MagicMock) -> None:
        '''Tests attaching a stdout handler successfully.'''
        mock_handler = MagicMock()
        mock_stream_handler_cls.return_value = mock_handler
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)

        self.assertTrue(manager.set_stdout())
        self.mock_logger.addHandler.assert_called_once_with(mock_handler)

    @patch('ats_utilities.logger.handler.engine.StreamHandler')
    def test_set_stdout_failure(self, mock_stream_handler_cls: MagicMock) -> None:
        '''Tests set_stdout returns False on OSError.'''
        mock_stream_handler_cls.side_effect = OSError('stream error')
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)

        self.assertFalse(manager.set_stdout())
        self.mock_logger.addHandler.assert_not_called()

    @patch('ats_utilities.logger.handler.engine.FileHandler')
    def test_set_log_file_replaces_existing_handler(self, mock_file_handler_cls: MagicMock) -> None:
        '''Tests replacing an existing FileHandler closes and removes it.'''
        existing_file_handler = MagicMock(spec=FileHandler)
        existing_stream_handler = MagicMock(spec=StreamHandler)
        self.mock_logger.handlers = [existing_file_handler, existing_stream_handler]
        new_handler = MagicMock()
        mock_file_handler_cls.return_value = new_handler
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)

        with patch('ats_utilities.logger.handler.engine.isinstance', side_effect=lambda obj, cls: (
            (obj is self.mock_logger.handlers and cls is list)
            or (obj is existing_file_handler and cls is mock_file_handler_cls)
        )):
            self.assertTrue(manager.set_log_file('new.log'))

        self.mock_logger.removeHandler.assert_called_once_with(existing_file_handler)
        existing_file_handler.close.assert_called_once()

    @patch('ats_utilities.logger.handler.engine.StreamHandler')
    def test_set_stdout_replaces_existing_handler(self, mock_stream_handler_cls: MagicMock) -> None:
        '''Tests replacing an existing StreamHandler closes and removes it.'''
        existing_stream = MagicMock(spec=StreamHandler)
        existing_file = MagicMock(spec=FileHandler)
        self.mock_logger.handlers = [existing_stream, existing_file]
        new_handler = MagicMock()
        mock_stream_handler_cls.return_value = new_handler
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)

        with patch('ats_utilities.logger.handler.engine.isinstance', side_effect=lambda obj, cls: (
            (obj is self.mock_logger.handlers and cls is list)
            or (obj is existing_stream and cls is mock_stream_handler_cls)
            or (obj is existing_file and cls in (mock_stream_handler_cls, FileHandler))
        )):
            self.assertTrue(manager.set_stdout())

        self.mock_logger.removeHandler.assert_called_once_with(existing_stream)
        existing_stream.close.assert_called_once()

    def test_str(self) -> None:
        '''Tests __str__ representation.'''
        manager = LogHandlerManager(self.mock_logger, self.mock_formatter)
        self.assertIn('LogHandlerManager', str(manager))


if __name__ == '__main__':
    main()
