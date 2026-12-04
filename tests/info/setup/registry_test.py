# -*- coding: UTF-8 -*-

'''
Module
    registry_test.py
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
    Unit tests for InfoBundleRegistry.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.context.factory import ContextBundleFactory
from ats_utilities.info.data import InfoData
from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.info.setup.dependencies import InfoBundleDependencies
from ats_utilities.info.setup.registry import InfoBundleRegistry

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleRegistryTest(TestCase):
    '''
        Defines unit tests for InfoBundleRegistry.

        It defines:

            :methods:
                | test_create_bundle_and_version - Verifies bundle creation and version string.
    '''

    def test_create_bundle_and_version(self) -> None:
        '''
            Verifies InfoBundleRegistry creates validated InfoBundle and reports version.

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
        ctx = ContextBundleFactory.create_bundle()
        bundle = InfoBundleRegistry.create_bundle(InfoBundleDependencies(data=data, context_bundle=ctx))
        self.assertIsInstance(bundle, InfoBundle)
        self.assertIs(bundle.data, data)
        self.assertIs(bundle.context_bundle, ctx)
        self.assertIsInstance(InfoBundleRegistry.get_version(), str)


if __name__ == '__main__':
    main()
