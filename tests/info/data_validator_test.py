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
    Unit tests for InfoDataValidator.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.data import InfoData
from ats_utilities.info.data_validator import InfoDataValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoDataValidatorTest(TestCase):
    '''
        Defines unit tests for InfoDataValidator.

        It defines:

            :methods:
                | test_valid_data - Verifies valid InfoData passes validation.
                | test_none_and_wrong_type - Verifies None and wrong types raise errors.
                | test_invalid_field_types_and_empty_required - Verifies invalid or empty fields fail.
    '''

    def test_valid_data(self) -> None:
        '''
            Verifies valid InfoData passes validation.

            :exceptions: None.
        '''
        data = InfoData(
            name='app',
            version='1.0',
            licence='GPL',
            build_date='2026',
            repository=None,
            organization=None,
            use_github=False,
            logo=None,
            log_file=None,
            info_ok=True
        )
        InfoDataValidator.validate(data)
        self.assertTrue(InfoDataValidator.is_valid(data))

    def test_none_and_wrong_type(self) -> None:
        '''
            Verifies None and non-InfoData instances fail validation.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            InfoDataValidator.validate(None)  # type: ignore[arg-type]
        with self.assertRaises(ATSTypeError):
            InfoDataValidator.validate('invalid')  # type: ignore[arg-type]
        self.assertFalse(InfoDataValidator.is_valid(None))  # type: ignore[arg-type]

    def test_invalid_field_types_and_empty_required(self) -> None:
        '''
            Verifies invalid field types and empty required strings fail validation.

            :exceptions: None.
        '''
        bad_name = InfoData(
            name=123,  # type: ignore[arg-type]
            version='1.0',
            licence='GPL',
            build_date='2026',
            repository=None,
            organization=None,
            use_github=False,
            logo=None,
            log_file=None,
            info_ok=True
        )
        empty_name = InfoData(
            name='',
            version='1.0',
            licence='GPL',
            build_date='2026',
            repository=None,
            organization=None,
            use_github=False,
            logo=None,
            log_file=None,
            info_ok=False
        )
        bad_bool = InfoData(
            name='app',
            version='1.0',
            licence='GPL',
            build_date='2026',
            repository=None,
            organization=None,
            use_github='yes',  # type: ignore[arg-type]
            logo=None,
            log_file=None,
            info_ok=True
        )
        self.assertFalse(InfoDataValidator.is_valid(bad_name))
        self.assertFalse(InfoDataValidator.is_valid(empty_name))
        self.assertFalse(InfoDataValidator.is_valid(bad_bool))


if __name__ == '__main__':
    main()
