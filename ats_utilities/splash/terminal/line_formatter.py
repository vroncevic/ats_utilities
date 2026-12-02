# -*- coding: UTF-8 -*-

'''
Module
    line_formatter.py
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
    Defines LineFormatter for centering splash screen console output lines.
'''

from __future__ import annotations

from sys import stdout

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.splash.data import CenterData
from ats_utilities.splash.data_validator import CenterDataValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class LineFormatter:
    '''
        Defines LineFormatter for centering console output lines.

        It defines:

            :methods:
                | format_centered - Computes a centered console line string.
                | write_centered - Centers a console line and writes it to stdout.
    '''

    @classmethod
    def format_centered(cls, position: CenterData, text: str) -> str:
        '''
            Computes a centered console line string.

            :param position: The position data for console output.
            :param text: Text to be centered.
            :return: Centered line string with trailing newline, or empty string if invalid.
            :exceptions: None.
        '''
        if not text:
            return ''

        try:
            CenterDataValidator.validate(position)

        except (ATSValueError, ATSTypeError):
            return ''

        start_position: float = (position.columns / 2) - 30
        number_of_tabs: int = int((start_position / 8) - 1 + position.additional_shifter)
        tabs: str = '\011' * number_of_tabs
        return f'{tabs}{text}\n'

    @classmethod
    def write_centered(cls, position: CenterData, text: str) -> None:
        '''
            Centers console line and writes text to stdout.

            :param position: The position data for console output.
            :param text: Text to be centered.
            :exceptions: None.
        '''
        formatted: str = cls.format_centered(position, text)
        if formatted:
            stdout.write(formatted)
