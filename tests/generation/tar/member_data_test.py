# -*- coding: UTF-8 -*-

'''
Module
    member_data_test.py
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
    Unit tests for TarMemberData class.
'''

from __future__ import annotations

from dataclasses import FrozenInstanceError
from tarfile import TarFile, TarInfo
from unittest import TestCase, main
from unittest.mock import MagicMock

from ats_utilities.generation.tar.member_data import TarMemberData

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class TarMemberDataTest(TestCase):
    '''
        Defines unit tests for TarMemberData.

        It defines:

            :methods:
                | setUp - Prepares valid TarMemberData instance.
                | test_init_and_to_dict - Verifies fields and dictionary conversion.
                | test_frozen - Verifies immutability of TarMemberData.
    '''

    def setUp(self) -> None:
        '''
            Prepares valid TarMemberData instance.

            :exceptions: None.
        '''
        self.data = TarMemberData(
            tar=MagicMock(spec=TarFile),
            member=MagicMock(spec=TarInfo),
            dest_full_path='/tmp/out/file.txt',
            vals={'name': 'proj'}
        )

    def test_init_and_to_dict(self) -> None:
        '''
            Verifies TarMemberData fields and to_dict output.

            :exceptions: None.
        '''
        self.assertEqual(self.data.dest_full_path, '/tmp/out/file.txt')
        as_dict = self.data.to_dict()
        self.assertEqual(as_dict['vals'], {'name': 'proj'})

    def test_frozen(self) -> None:
        '''
            Verifies TarMemberData is frozen.

            :exceptions: None.
        '''
        with self.assertRaises(FrozenInstanceError):
            self.data.dest_full_path = '/tmp/other'  # type: ignore[misc]


if __name__ == '__main__':
    main()
