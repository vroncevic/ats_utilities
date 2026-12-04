# -*- coding: UTF-8 -*-

'''
Module
    imanager_test.py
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
    Unit tests for IInfoManager protocol.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.context.factory import ContextBundleFactory
from ats_utilities.info.data import InfoData
from ats_utilities.info.engine import InfoManager
from ats_utilities.info.imanager import IInfoManager
from ats_utilities.info.setup.bundle import InfoBundle

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class IInfoManagerTest(TestCase):
    '''
        Defines unit tests for IInfoManager protocol conformance.

        It defines:

            :methods:
                | test_protocol_conformance - Verifies InfoManager satisfies IInfoManager.
                | test_protocol_non_conformance - Verifies incomplete objects fail isinstance check.
    '''

    def test_protocol_conformance(self) -> None:
        '''
            Verifies InfoManager structurally satisfies IInfoManager.

            :exceptions: None.
        '''
        bundle = InfoBundle(
            data=InfoData(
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
            ),
            context_bundle=ContextBundleFactory.create_bundle()
        )
        manager = InfoManager(bundle)
        self.assertIsInstance(manager, IInfoManager)

    def test_protocol_non_conformance(self) -> None:
        '''
            Verifies non-conforming objects fail IInfoManager isinstance check.

            :exceptions: None.
        '''
        self.assertNotIsInstance(object(), IInfoManager)


if __name__ == '__main__':
    main()
