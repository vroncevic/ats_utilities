# -*- coding: UTF-8 -*-

'''
Module
    paths_test.py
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
    Unit tests for path utility functions in ats_utilities.utils.paths.
'''

from __future__ import annotations

from unittest import TestCase, main
from unittest.mock import MagicMock, patch

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.utils.paths import (
    is_excluded_path, normalize_path, resolve_relative_path
)

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class PathsTest(TestCase):
    '''
        Defines class PathsTest with method(s).
        Tests normalize_path, resolve_relative_path, and is_excluded_path.
    '''

    def test_normalize_path(self) -> None:
        '''
            Tests normalize_path logic.

            :exceptions: None.
        '''
        self.assertEqual(normalize_path('a\\b\\c', 'pathstest::test_normalize_path'), 'a/b/c')
        self.assertEqual(normalize_path('/a/b/c', 'pathstest::test_normalize_path'), 'a/b/c')
        self.assertEqual(normalize_path('C:\\a\\b', 'pathstest::test_normalize_path'), 'C:/a/b')

    def test_normalize_path_mock_drive(self) -> None:
        '''
            Tests normalize_path with a mocked drive path.

            :exceptions: None.
        '''
        mock_path = MagicMock()
        mock_path.drive = 'C:'
        mock_path.parts = ('C:', 'a', 'b')
        mock_path.as_posix.return_value = 'a/b'

        with patch('ats_utilities.utils.paths.PurePosixPath', return_value=mock_path):
            result = normalize_path('C:\\a\\b', 'pathstest::test_normalize_path_mock_drive')
            self.assertEqual(result, 'a/b')

    def test_normalize_path_exceptions(self) -> None:
        '''
            Tests normalize_path error handling.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            normalize_path('', 'pathstest::test_normalize_path_exceptions')
        with self.assertRaises(ATSTypeError):
            normalize_path(123, 'pathstest::test_normalize_path_exceptions')  # type: ignore

    def test_resolve_relative_path(self) -> None:
        '''
            Tests resolve_relative_path logic.

            :exceptions: None.
        '''
        self.assertEqual(resolve_relative_path('a/b/c', 'a/b/c', 'pathstest::test_resolve'), '')
        self.assertEqual(resolve_relative_path('a/b/c', 'a/b', 'pathstest::test_resolve'), 'c')
        self.assertIsNone(resolve_relative_path('a/b/c', 'x/y', 'pathstest::test_resolve'))

    def test_resolve_relative_path_exceptions(self) -> None:
        '''
            Tests resolve_relative_path error handling.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            resolve_relative_path('', 'a/b', 'pathstest::test_resolve_exceptions')
        with self.assertRaises(ATSValueError):
            resolve_relative_path('a/b', '', 'pathstest::test_resolve_exceptions')
        with self.assertRaises(ATSTypeError):
            resolve_relative_path(123, 'a/b', 'pathstest::test_resolve_exceptions')  # type: ignore

    def test_is_excluded_path(self) -> None:
        '''
            Tests is_excluded_path logic.

            :exceptions: None.
        '''
        self.assertTrue(is_excluded_path('a/b/c.py', ['*.py'], 'pathstest::test_excluded'))
        self.assertTrue(is_excluded_path('a/b/c', ['**/b/**'], 'pathstest::test_excluded'))
        self.assertFalse(is_excluded_path('a/b/c.txt', ['*.py'], 'pathstest::test_excluded'))

    def test_is_excluded_path_exceptions(self) -> None:
        '''
            Tests is_excluded_path error handling.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            is_excluded_path('', ['*.py'], 'pathstest::test_excluded_exceptions')
        with self.assertRaises(ATSValueError):
            is_excluded_path('a/b', [], 'pathstest::test_excluded_exceptions')
        with self.assertRaises(ATSTypeError):
            is_excluded_path(123, ['*.py'], 'pathstest::test_excluded_exceptions')  # type: ignore


if __name__ == '__main__':
    main()
