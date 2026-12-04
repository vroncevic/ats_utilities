# -*- coding: UTF-8 -*-

'''
Module
    schema_test.py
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
    Unit tests for InfoSchema.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.setup.keys import InfoBundleKeys
from ats_utilities.info.setup.schema import InfoSchema

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoSchemaTest(TestCase):
    '''
        Defines unit tests for InfoSchema.

        It defines:

            :methods:
                | test_keys_and_optional_flags - Verifies config key groups and optionality.
                | test_get_field_name - Verifies field name lookup and error handling.
    '''

    def test_keys_and_optional_flags(self) -> None:
        '''
            Verifies config keys, required keys, and optional key check.

            :exceptions: None.
        '''
        all_keys = InfoSchema.get_config_keys()
        req_keys = InfoSchema.get_required_config_keys()
        self.assertEqual(len(all_keys), 10)
        self.assertEqual(len(req_keys), 4)
        self.assertFalse(InfoSchema.is_optional_config_key(InfoBundleKeys.ATS_NAME))
        self.assertTrue(InfoSchema.is_optional_config_key(InfoBundleKeys.ATS_LOGO_PATH))
        self.assertEqual(len(InfoSchema.get_config_keys_to_field_names()), 10)

    def test_get_field_name(self) -> None:
        '''
            Verifies get_field_name returns InfoData field name or raises ATSValueError.

            :exceptions: None.
        '''
        self.assertEqual(InfoSchema.get_field_name(InfoBundleKeys.ATS_NAME), 'name')
        self.assertEqual(InfoSchema.get_field_name(InfoBundleKeys.ATS_LOGO_PATH), 'logo')
        with self.assertRaises(ATSValueError):
            InfoSchema.get_field_name('unknown_key')


if __name__ == '__main__':
    main()
