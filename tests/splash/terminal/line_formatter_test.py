# -*- coding: UTF-8 -*-

'''
Module
    line_formatter_test.py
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
    Unit tests for LineFormatter class.
'''

from __future__ import annotations

from unittest import TestCase, main
from unittest.mock import MagicMock, patch

from ats_utilities.splash.data import CenterData
from ats_utilities.splash.terminal.line_formatter import LineFormatter

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class LineFormatterTest(TestCase):
    '''
        Defines class LineFormatterTest with method(s).
        Tests LineFormatter console centering logic.
    '''

    @patch('ats_utilities.splash.terminal.line_formatter.stdout.write')
    def test_write_centered_valid(self, mock_write: MagicMock) -> None:
        '''
            Tests centering valid text with valid CenterData.

            :exceptions: None.
        '''
        LineFormatter.write_centered(CenterData(columns=80, additional_shifter=2), 'hello')
        mock_write.assert_called_once()
        self.assertIn('hello', mock_write.call_args[0][0])

    @patch('ats_utilities.splash.terminal.line_formatter.stdout.write')
    def test_write_centered_empty_or_invalid(self, mock_write: MagicMock) -> None:
        '''
            Tests empty text or invalid CenterData skips writing.

            :exceptions: None.
        '''
        LineFormatter.write_centered(CenterData(columns=80, additional_shifter=0), '')
        LineFormatter.write_centered(CenterData(columns='bad', additional_shifter=0), 'hello')  # type: ignore
        mock_write.assert_not_called()


if __name__ == '__main__':
    main()
