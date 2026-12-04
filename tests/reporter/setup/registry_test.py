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
    Unit tests for ReporterRegistry class.
'''

from __future__ import annotations

import unittest

from ats_utilities.checker.engine import Checker
from ats_utilities.logger.engine import Logger
from ats_utilities.reporter.setup.bundle import ReporterBundle
from ats_utilities.reporter.setup.registry import ReporterRegistry
from ats_utilities.reporter.theme.engine import ConsoleTheme
from ats_utilities.reporter.setup.dependencies import ReporterBundleDependencies
from ats_utilities.reporter.setup.factory import ReporterBundleFactory

__author__: str = 'Vladimir Roncevic'
__copyright__: str = '(C) 2027, https://vroncevic.github.io/ats_utilities'
__credits__: list[str] = ['Vladimir Roncevic', 'Python Software Foundation']
__license__: str = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__: str = '3.4.9'
__maintainer__: str = 'Vladimir Roncevic'
__email__: str = 'elektron.ronca@gmail.com'
__status__: str = 'Development'


class RegistryTest(unittest.TestCase):
    '''
        Defines class RegistryTest with attribute(s) and method(s).
        Tests ReporterRegistry logic.
    '''

    def test_create_bundle(self) -> None:
        factory_bundle = ReporterBundleFactory.create_bundle()
        bundle = ReporterRegistry.create_bundle(
            ReporterBundleDependencies(
                checker=factory_bundle.checker,
                theme=factory_bundle.theme,
                logger=factory_bundle.logger
            )
        )
        self.assertIsInstance(bundle, ReporterBundle)
        self.assertIsInstance(bundle.checker, Checker)
        self.assertIsInstance(bundle.theme, ConsoleTheme)
        self.assertIsInstance(bundle.logger, Logger)


    def test_get_version(self, *args: object) -> None:
        '''
            Tests get_version method.

            :exceptions: None.
        '''
        version = ReporterRegistry.get_version()
        self.assertIsInstance(version, str)


if __name__ == "__main__":
    unittest.main()
