# -*- coding: UTF-8 -*-

'''
Module
    data_test.py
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
    Unit tests for TarData class.
'''

from __future__ import annotations

from dataclasses import FrozenInstanceError
from unittest import TestCase, main

from ats_utilities.generation.tar.data import TarData

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class TarDataTest(TestCase):
    '''
        Defines unit tests for TarData.

        It defines:

            :methods:
                | setUp - Prepares valid TarData parameters.
                | test_init_and_to_dict - Verifies initialization and dictionary conversion.
                | test_frozen - Verifies immutability of TarData.
    '''

    def setUp(self) -> None:
        '''
            Prepares valid TarData parameters.

            :exceptions: None.
        '''
        self.data = TarData(
            archive_path='archive.tgz',
            target_dir='/tmp/out',
            source_dir='src',
            path_replacements={'a': 'b'},
            exclude_patterns=('*.pyc',),
            vals={'name': 'proj'}
        )

    def test_init_and_to_dict(self) -> None:
        '''
            Verifies TarData fields and to_dict output.

            :exceptions: None.
        '''
        self.assertEqual(self.data.archive_path, 'archive.tgz')
        self.assertEqual(self.data.target_dir, '/tmp/out')
        as_dict = self.data.to_dict()
        self.assertEqual(as_dict['source_dir'], 'src')
        self.assertEqual(as_dict['vals'], {'name': 'proj'})

    def test_frozen(self) -> None:
        '''
            Verifies TarData is frozen.

            :exceptions: None.
        '''
        with self.assertRaises(FrozenInstanceError):
            self.data.archive_path = 'other.tgz'  # type: ignore[misc]


if __name__ == '__main__':
    main()
