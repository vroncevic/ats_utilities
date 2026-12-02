# -*- coding: UTF-8 -*-

'''
Module
    keys_test.py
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
    Unit tests for InfoBundleKeys.
'''

from __future__ import annotations

from types import MappingProxyType
from unittest import TestCase, main

from ats_utilities.context.bundle import ContextBundle
from ats_utilities.info.data import InfoData
from ats_utilities.info.setup.keys import InfoBundleKeys

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleKeysTest(TestCase):
    '''
        Defines unit tests for InfoBundleKeys.

        It defines:

            :methods:
                | test_dependency_and_option_mappings - Verifies dependency and option type mappings.
    '''

    def test_dependency_and_option_mappings(self) -> None:
        '''
            Verifies dependency and option mappings are immutable and typed properly.

            :exceptions: None.
        '''
        dep_map = InfoBundleKeys.get_dependency_to_type()
        opt_map = InfoBundleKeys.get_option_to_type()
        self.assertIsInstance(dep_map, MappingProxyType)
        self.assertIsInstance(opt_map, MappingProxyType)
        self.assertIs(dep_map[InfoBundleKeys.DEPENDENCY_DATA], InfoData)
        self.assertIs(dep_map[InfoBundleKeys.DEPENDENCY_CONTEXT_BUNDLE], ContextBundle)
        self.assertIn(InfoBundleKeys.OPTION_INFO, opt_map)
        self.assertIs(opt_map[InfoBundleKeys.OPTION_CONTEXT_BUNDLE], ContextBundle)


if __name__ == '__main__':
    main()
