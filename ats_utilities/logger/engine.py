# -*- coding: UTF-8 -*-

'''
Module
    engine.py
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
    Defines the Logger class with attribute(s) and method(s).
    Provides an API for the logging functionality.
'''

from __future__ import annotations

from dataclasses import replace

from ats_utilities.logger.setup.bundle import LoggerBundle
from ats_utilities.logger.setup.validator import LoggerBundleValidator
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class Logger:
    '''
        Defines the Logger class with attribute(s) and method(s).
        Provides an API for the logging functionality.

        It defines:

            :attributes:
                | _bundle - The immutable LoggerBundle containing logger collaborators.
                | _is_output_ready - Indicates if an output handler is active or buffering stopped.
                | _is_initialized - Indicates if the logger is initialized.
            :methods:
                | __init__ - Initializes the logger.
                | get_bundle - Gets the current logger configuration bundle.
                | update_bundle - Updates the logger configuration bundle.
                | configure_output - Configures output handlers, log level, and buffering.
                | write_log - Writes the message to the log output.
                | __str__ - Returns the logger as a string representation.
    '''

    _bundle: LoggerBundle
    _is_output_ready: bool
    _is_initialized: bool

    def __init__(self, own: LoggerBundle) -> None:
        '''
            Initializes the logger.

            :param own: The component bundle with logger and logging parameters.
            :exceptions:
                | ATSValueError: The logger bundle must be provided and have proper values.
                | ATSTypeError:  The logger bundle must be an instance of LoggerBundle.
                |                and its attributes must be instances of their
                |                respective interfaces and types.
        '''
        self._is_initialized = False
        LoggerBundleValidator.validate(own)
        self._bundle = own
        self._is_output_ready = own.has_file_handler
        self._is_initialized = own.logger.has_handlers()

    def get_bundle(self) -> LoggerBundle:
        '''
            Gets the current logger configuration bundle.

            :return: The LoggerBundle containing the current logger setup.
            :exceptions: None.
        '''
        return replace(self._bundle, has_file_handler=self._is_output_ready)

    def update_bundle(self, bundle: LoggerBundle) -> bool:
        '''
            Updates the logger configuration using a logger bundle.

            :param bundle: The logger bundle with logger and logging parameters.
            :return: True if configuration was successfully updated, otherwise False.
            :exceptions: None.
        '''
        try:
            LoggerBundleValidator.validate(bundle)
            self._bundle = bundle
            self._is_output_ready = bundle.has_file_handler
            self._is_initialized = bundle.logger.has_handlers()

            return True

        except (ATSValueError, ATSTypeError):
            return False

    def configure_output(
        self,
        *,
        log_file: str | None = None,
        use_stdout: bool = False,
        level: int | None = None,
        stop_buffering: bool = False
    ) -> bool:
        '''
            Configures output handlers, log level, and buffering state.

            :param log_file: Optional log file path to attach.
            :param use_stdout: Whether to attach a stdout stream handler.
            :param level: Optional logging level to set.
            :param stop_buffering: Whether to flush and stop early log buffering.
            :return: True if configuration succeeded, otherwise False.
            :exceptions: None.
        '''
        if level is not None:
            self._bundle.logger.set_level(level)

        if log_file is not None:
            if not self._bundle.handler_manager.set_log_file(log_file):
                return False
            self._is_output_ready = True
            if self._bundle.buffer.is_enabled:
                self._bundle.buffer.flush(self._bundle.logger)

        if use_stdout:
            if not self._bundle.handler_manager.set_stdout():
                return False
            self._is_output_ready = True
            if self._bundle.buffer.is_enabled:
                self._bundle.buffer.flush(self._bundle.logger)

        if stop_buffering:
            if self._is_output_ready and self._bundle.buffer.is_enabled:
                self._bundle.buffer.flush(self._bundle.logger)
            self._bundle.buffer.clear()
            self._is_output_ready = True

        return True

    def write_log(self, level: int, message: str) -> None:
        '''
            Writes the message to the log.

            :param level: The log level.
            :param message: The message to be logged.
            :exceptions: None.
        '''
        if not message or not isinstance(message, str):
            return

        processed_message: str = self._bundle.message_processor.process(message)

        if not self._is_output_ready and self._bundle.buffer.is_enabled:
            self._bundle.buffer.add(level, processed_message)

        self._bundle.logger.log(level, processed_message)

    def __str__(self) -> str:
        '''
            Returns the logger as a string representation.

            :return: The logger as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
