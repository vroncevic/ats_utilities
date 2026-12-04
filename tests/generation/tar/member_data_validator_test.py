# -*- coding: UTF-8 -*-

'''
Module
    member_data_validator_test.py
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
    Unit tests for TarMemberDataValidator.
'''

from __future__ import annotations

from tarfile import TarFile, TarInfo
from unittest import TestCase, main
from unittest.mock import MagicMock

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.generation.tar.member_data import TarMemberData
from ats_utilities.generation.tar.member_data_validator import TarMemberDataValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class TarMemberDataValidatorTest(TestCase):
    '''
        Defines unit tests for TarMemberDataValidator.

        It defines:

            :methods:
                | test_valid_member_data - Verifies valid TarMemberData passes validation.
                | test_invalid_member_data - Verifies None and mistyped fields fail validation.
    '''

    def test_valid_member_data(self) -> None:
        '''
            Verifies valid TarMemberData passes validation.

            :exceptions: None.
        '''
        data = TarMemberData(
            tar=MagicMock(spec=TarFile),
            member=MagicMock(spec=TarInfo),
            dest_full_path='/tmp/a.txt',
            vals={}
        )
        TarMemberDataValidator.validate(data)
        self.assertTrue(TarMemberDataValidator.is_valid(data))

    def test_invalid_member_data(self) -> None:
        '''
            Verifies None, wrong container type, and invalid field types fail validation.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            TarMemberDataValidator.validate(None)  # type: ignore[arg-type]
        with self.assertRaises(ATSTypeError):
            TarMemberDataValidator.validate('invalid')  # type: ignore[arg-type]
        bad_field = TarMemberData(
            tar='not_tar',  # type: ignore[arg-type]
            member=MagicMock(spec=TarInfo),
            dest_full_path='/tmp/a.txt',
            vals={}
        )
        self.assertFalse(TarMemberDataValidator.is_valid(bad_field))


if __name__ == '__main__':
    main()
