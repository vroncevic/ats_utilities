# -*- coding: UTF-8 -*-

'''
Module
    dependencies_test.py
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
    Unit tests for InfoBundleDependencies TypedDict.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.context.factory import ContextBundleFactory
from ats_utilities.info.data import InfoData
from ats_utilities.info.setup.dependencies import InfoBundleDependencies

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleDependenciesTest(TestCase):
    '''
        Defines unit tests for InfoBundleDependencies.

        It defines:

            :methods:
                | test_dependencies_structure - Verifies keys of InfoBundleDependencies.
    '''

    def test_dependencies_structure(self) -> None:
        '''
            Verifies InfoBundleDependencies stores data and context_bundle.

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
        deps = InfoBundleDependencies(data=data, context_bundle=ctx)
        self.assertIs(deps['data'], data)
        self.assertIs(deps['context_bundle'], ctx)


if __name__ == '__main__':
    main()
