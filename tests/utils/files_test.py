# -*- coding: UTF-8 -*-

'''
Module
    files_test.py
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
    Unit tests for file utility functions in ats_utilities.utils.files.
'''

from __future__ import annotations

from os.path import exists, join
from shutil import rmtree
from tempfile import mkdtemp
from unittest import TestCase, main

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.utils.files import check_file_exists, write_content

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class FilesTest(TestCase):
    '''
        Defines class FilesTest with method(s).
        Tests check_file_exists and write_content utilities.
    '''

    def setUp(self) -> None:
        '''
            Sets up temporary directory.

            :exceptions: None.
        '''
        self._temp_dir = mkdtemp()

    def tearDown(self) -> None:
        '''
            Cleans up temporary directory.

            :exceptions: None.
        '''
        rmtree(self._temp_dir)

    def test_check_file_exists_valid(self) -> None:
        '''
            Tests check_file_exists with valid file.

            :exceptions: None.
        '''
        file_path = join(self._temp_dir, 'test.txt')
        with open(file_path, 'w', encoding='utf-8') as handle:
            handle.write('hello')
        check_file_exists(file_path, 'filestest::test_check_file_exists_valid')

    def test_check_file_exists_invalid(self) -> None:
        '''
            Tests check_file_exists with missing file.

            :exceptions: None.
        '''
        file_path = join(self._temp_dir, 'nonexistent.txt')
        with self.assertRaises(ATSValueError) as ctx:
            check_file_exists(file_path, 'filestest::test_check_file_exists_invalid')
        self.assertIn('file at the provided path does not exist', str(ctx.exception))

    def test_check_file_exists_empty_or_invalid_type(self) -> None:
        '''
            Tests check_file_exists exceptions.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            check_file_exists('', 'filestest::test_check_file_exists_empty_or_invalid_type')

        with self.assertRaises(ATSTypeError):
            check_file_exists(123, 'filestest::test_check_file_exists_empty_or_invalid_type')  # type: ignore

    def test_write_content(self) -> None:
        '''
            Tests write_content with string and bytes.

            :exceptions: None.
        '''
        file_path_str = join(self._temp_dir, 'subdir', 'test_str.txt')
        file_path_bytes = join(self._temp_dir, 'subdir', 'test_bytes.bin')

        write_content(file_path_str, 'hello world', 'filestest::test_write_content')
        self.assertTrue(exists(file_path_str))
        with open(file_path_str, 'r', encoding='utf-8') as handle:
            self.assertEqual(handle.read(), 'hello world')

        write_content(file_path_bytes, b'hello bytes', 'filestest::test_write_content')
        self.assertTrue(exists(file_path_bytes))
        with open(file_path_bytes, 'rb') as handle:
            self.assertEqual(handle.read(), b'hello bytes')

    def test_write_content_exceptions(self) -> None:
        '''
            Tests write_content error handling.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            write_content('', 'hello', 'filestest::test_write_content_exceptions')
        with self.assertRaises(ATSValueError):
            write_content('path', '', 'filestest::test_write_content_exceptions')
        with self.assertRaises(ATSTypeError):
            write_content(123, 'hello', 'filestest::test_write_content_exceptions')  # type: ignore


if __name__ == '__main__':
    main()
