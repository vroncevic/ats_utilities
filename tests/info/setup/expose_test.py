# -*- coding: UTF-8 -*-

'''
Module
    expose_test.py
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
    Unit tests for InfoExpose.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.setup.expose import InfoExpose
from ats_utilities.info.setup.keys import InfoBundleKeys

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoExposeTest(TestCase):
    '''
        Defines unit tests for InfoExpose.

        It defines:

            :methods:
                | test_get_required - Verifies required key extraction and error on missing key.
                | test_get_optional - Verifies optional key extraction and fallback default.
    '''

    def test_get_required(self) -> None:
        '''
            Verifies get_required returns present value and raises on missing key.

            :exceptions: None.
        '''
        config = {InfoBundleKeys.ATS_NAME: 'mytool'}
        self.assertEqual(InfoExpose.get_required(config, InfoBundleKeys.ATS_NAME), 'mytool')
        with self.assertRaises(ATSValueError):
            InfoExpose.get_required(config, InfoBundleKeys.ATS_VERSION)

    def test_get_optional(self) -> None:
        '''
            Verifies get_optional returns value when present and default when absent.

            :exceptions: None.
        '''
        config = {InfoBundleKeys.ATS_LOGO_PATH: 'logo.png'}
        self.assertEqual(InfoExpose.get_optional(config, InfoBundleKeys.ATS_LOGO_PATH), 'logo.png')
        self.assertIsNone(InfoExpose.get_optional(config, InfoBundleKeys.ATS_REPOSITORY))
        self.assertEqual(InfoExpose.get_optional(config, InfoBundleKeys.ATS_REPOSITORY, 'n/a'), 'n/a')


if __name__ == '__main__':
    main()
