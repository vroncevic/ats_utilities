# -*- coding: UTF-8 -*-

'''
Module
    data_validator_test.py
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
    Unit tests for TarDataValidator.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.generation.tar.data import TarData
from ats_utilities.generation.tar.data_validator import TarDataValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class TarDataValidatorTest(TestCase):
    '''
        Defines unit tests for TarDataValidator.

        It defines:

            :methods:
                | test_valid_data - Verifies valid TarData passes validation.
                | test_invalid_data - Verifies None and mistyped fields fail validation.
    '''

    def test_valid_data(self) -> None:
        '''
            Verifies valid TarData passes validation.

            :exceptions: None.
        '''
        data = TarData(
            archive_path='a.tgz',
            target_dir='/tmp',
            source_dir='src',
            path_replacements={},
            exclude_patterns=(),
            vals={}
        )
        TarDataValidator.validate(data)
        self.assertTrue(TarDataValidator.is_valid(data))

    def test_invalid_data(self) -> None:
        '''
            Verifies None, wrong container type, and invalid field types fail validation.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            TarDataValidator.validate(None)  # type: ignore[arg-type]
        with self.assertRaises(ATSTypeError):
            TarDataValidator.validate('invalid')  # type: ignore[arg-type]
        bad_field = TarData(
            archive_path=123,  # type: ignore[arg-type]
            target_dir='/tmp',
            source_dir='src',
            path_replacements={},
            exclude_patterns=(),
            vals={}
        )
        self.assertFalse(TarDataValidator.is_valid(bad_field))


if __name__ == '__main__':
    main()
