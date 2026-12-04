# -*- coding: UTF-8 -*-

'''
Module
    ilogger.py
Copyright
    Copyright (C) 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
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
    Defines the abstract class ILogger with method(s).
    Provides an interface for the logger.
'''

from __future__ import annotations

from typing import Protocol, runtime_checkable

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


@runtime_checkable
class ILogger[ConfigType, LogFileType, LogLevelType, MessageType](Protocol):
    '''
        Defines the abstract class ILogger with method(s).
        Provides an interface for the logger.

        It defines:

            :methods:
                | get_bundle - Gets the current logger configuration bundle.
                | update_bundle - Updates the logger configuration bundle.
                | configure_output - Configures output handlers, log level, and buffering.
                | write_log - Writes the message to the log output.
                | __str__ - Returns the logger as a string representation.
    '''

    def get_bundle(self) -> ConfigType:
        '''
            Gets the current logger configuration bundle.

            :return: The logger configuration bundle.
        '''


    def update_bundle(self, bundle: ConfigType) -> bool:
        '''
            Updates the logger configuration bundle.

            :param bundle: The logger configuration bundle.
            :return: True if successful, otherwise False.
        '''


    def configure_output(
        self,
        *,
        log_file: LogFileType | None = None,
        use_stdout: bool = False,
        level: LogLevelType | None = None,
        stop_buffering: bool = False
    ) -> bool:
        '''
            Configures output handlers, log level, and buffering state.

            :param log_file: Optional log file path to attach.
            :param use_stdout: Whether to attach a stdout stream handler.
            :param level: Optional logging level to set.
            :param stop_buffering: Whether to flush and stop early log buffering.
            :return: True if configuration succeeded, otherwise False.
        '''


    def write_log(self, level: LogLevelType, message: MessageType) -> None:
        '''
            Writes the message to the log output.

            :param level: The log message level.
            :param message: The message to be logged.
        '''


    def __str__(self) -> str:
        '''
            Returns the logger as a string representation.

            :return: The logger as a string representation.
        '''
