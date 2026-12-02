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
    Unit tests for ConfigIOBundleRegistry class.
'''

from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from ats_utilities.context.bundle import ContextBundle
from ats_utilities.checker.ichecker import IChecker
from ats_utilities.logger.ilogger import ILogger
from ats_utilities.reporter.ireporter import IReporter
from ats_utilities.config_io.processor.iconfig_processor import IConfigProcessor
from ats_utilities.config_io.setup.bundle import ConfigIOBundle
from ats_utilities.config_io.setup.registry import ConfigIOBundleRegistry
from ats_utilities.config_io.setup.dependencies import ConfigIOBundleDependencies


class ConfigIORegistryTest(unittest.TestCase):
    '''
        Defines class ConfigIORegistryTest with attribute(s) and method(s).
        Tests ConfigIOBundleRegistry logic.
    '''

    def test_create_bundle(self) -> None:
        """Tests create_bundle on ConfigIOBundleRegistry."""
        mock_processor = MagicMock(spec=IConfigProcessor)
        mock_context = MagicMock(spec=ContextBundle)
        mock_context.checker = MagicMock(spec=IChecker)
        mock_context.logger = MagicMock(spec=ILogger)
        mock_context.reporter = MagicMock(spec=IReporter)
        mock_context.verbose = True

        dependencies = ConfigIOBundleDependencies(
            file_path="/tmp/config.json",
            processor=mock_processor,
            context_bundle=mock_context
        )
        bundle = ConfigIOBundleRegistry.create_bundle(dependencies)

        self.assertIsInstance(bundle, ConfigIOBundle)
        self.assertEqual(bundle.file_path, "/tmp/config.json")
        self.assertIs(bundle.processor, mock_processor)
        self.assertIs(bundle.context_bundle, mock_context)


    def test_get_version(self, *args: object) -> None:
        '''
            Tests get_version method.

            :exceptions: None.
        '''
        version = ConfigIOBundleRegistry.get_version()
        self.assertIsInstance(version, str)


if __name__ == "__main__":
    unittest.main()
