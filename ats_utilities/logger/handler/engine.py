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
    Defines the LogHandlerManager class with attribute(s) and method(s).
    Provides an API for managing the logger output handlers.
'''

from __future__ import annotations

from sys import stdout
from logging import Logger, FileHandler, StreamHandler, Formatter

from ats_utilities.logger.formatter.iformatter import ILogFormatter
from ats_utilities.validation.check_value import not_none
from ats_utilities.validation.check_type import istype
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class LogHandlerManager:
    '''
        Defines the LogHandlerManager class with attribute(s) and method(s).
        Provides an API for managing the logger output handlers.

        It defines:

            :attributes:
                | _logger - The underlying standard logger to be managed.
                | _formatter - The log formatter for attached handlers.
            :methods:
                | __init__ - Initializes the log handler manager.
                | set_log_file - Configures the file output handler.
                | set_stdout - Configures the stdout stream handler.
                | __str__ - Returns the log handler manager as a string representation.
    '''

    _logger: Logger
    _formatter: ILogFormatter

    def __init__(self, logger: Logger, formatter: ILogFormatter) -> None:
        '''
            Initializes the log handler manager.

            :param logger: The underlying standard logger to be managed.
            :param formatter: The log formatter for attached handlers.
            :exceptions:
                | ATSValueError: The logger or formatter must be provided.
                | ATSTypeError:  The logger or formatter has an invalid type.
        '''
        ctx: str = 'log_handler_manager::init(...)'
        not_none(logger, ctx, 'the logger must be provided')
        not_none(formatter, ctx, 'the formatter must be provided')
        istype(logger, Logger, ctx, 'the logger must be an instance of Logger')
        istype(formatter, ILogFormatter, ctx, 'the formatter must be an instance of ILogFormatter')

        self._logger = logger
        self._formatter = formatter

    def set_log_file(self, log_file: str) -> bool:
        '''
            Configures the file output handler.

            :param log_file: The log file path.
            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        try:
            handlers = getattr(self._logger, 'handlers', None)
            stale = [
                existing for existing in (handlers if isinstance(handlers, list) else ())
                if isinstance(existing, FileHandler)
            ]
            for existing in stale:
                self._logger.removeHandler(existing)
                existing.close()

            file_handler = FileHandler(log_file)
            file_handler.setFormatter(
                fmt=Formatter(
                    fmt=self._formatter.get_format(),
                    datefmt=self._formatter.get_date_format()
                )
            )
            self._logger.addHandler(file_handler)

            return True

        except (OSError, ValueError, TypeError):
            return False

    def set_stdout(self) -> bool:
        '''
            Configures the stdout stream handler.

            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        try:
            handlers = getattr(self._logger, 'handlers', None)
            stale = [
                existing for existing in (handlers if isinstance(handlers, list) else ())
                if isinstance(existing, StreamHandler) and not isinstance(existing, FileHandler)
            ]
            for existing in stale:
                self._logger.removeHandler(existing)
                existing.close()

            stdout_handler = StreamHandler(stdout)
            stdout_handler.setFormatter(
                fmt=Formatter(
                    fmt=self._formatter.get_format(),
                    datefmt=self._formatter.get_date_format()
                )
            )
            self._logger.addHandler(stdout_handler)

            return True

        except (OSError, ValueError, TypeError):
            return False

    def __str__(self) -> str:
        '''
            Returns the log handler manager as a string representation.

            :return: The log handler manager as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
