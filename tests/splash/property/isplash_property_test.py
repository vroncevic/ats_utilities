# -*- coding: UTF-8 -*-

'''
Module
    isplash_property_test.py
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
    Unit tests for ISplashProperty protocol interface.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.context.factory import ContextBundleFactory
from ats_utilities.splash.property.isplash_property import ISplashProperty
from ats_utilities.splash.property.splash_property import SplashProperty

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class ISplashPropertyTest(TestCase):
    '''
        Defines unit tests for ISplashProperty protocol conformance.

        It defines:

            :methods:
                | test_protocol_conformance - Verifies SplashProperty satisfies ISplashProperty.
                | test_protocol_non_conformance - Verifies incomplete objects fail isinstance check.
    '''

    def test_protocol_conformance(self) -> None:
        '''
            Verifies SplashProperty structurally satisfies ISplashProperty.

            :exceptions: None.
        '''
        splash_prop = SplashProperty(ContextBundleFactory.create_bundle())
        self.assertIsInstance(splash_prop, ISplashProperty)

    def test_protocol_non_conformance(self) -> None:
        '''
            Verifies non-conforming objects fail ISplashProperty isinstance check.

            :exceptions: None.
        '''
        self.assertNotIsInstance(object(), ISplashProperty)


if __name__ == '__main__':
    main()
