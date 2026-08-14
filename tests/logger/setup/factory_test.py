# -*- coding: UTF-8 -*-

'''
Module
    factory_test.py
Copyright
    Copyright (C) 2017 - 2026 Vladimir Roncevic <elektron.ronca@gmail.com>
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
    Unit tests for LoggerBundleFactory class.
'''

from __future__ import annotations

import logging
import unittest
from unittest.mock import patch, MagicMock

from ats_utilities.logger.setup.bundle import LoggerBundle
from ats_utilities.logger.setup.factory import LoggerBundleFactory


class FactoryTest(unittest.TestCase):
    '''
        Defines class FactoryTest with attribute(s) and method(s).
        Tests LoggerBundleFactory static factory logic.
    '''

    def test_create_default_bundle(self) -> None:
        bundle = LoggerBundleFactory.create_bundle({
            "log_file": "test_factory.log",
            "log_level": logging.WARNING
        })
        self.assertIsInstance(bundle, LoggerBundle)
        self.assertTrue(bundle.has_file_handler)

    def test_create_default_bundle_without_parameters(self) -> None:
        bundle = LoggerBundleFactory.create_bundle()
        self.assertIsInstance(bundle, LoggerBundle)
        self.assertFalse(bundle.has_file_handler)

    @patch("ats_utilities.logger.setup.factory.getLogger")
    def test_create_default_bundle_configures_stream(self, mock_get_logger: MagicMock) -> None:
        mock_logger = MagicMock(spec=logging.Logger)
        mock_logger.hasHandlers.return_value = False
        mock_get_logger.return_value = mock_logger

        with patch("ats_utilities.logger.setup.factory.basicConfig") as mock_basic_config:
            bundle = LoggerBundleFactory.create_bundle({"log_file": None})
            mock_basic_config.assert_called_once()
            args, kwargs = mock_basic_config.call_args
            self.assertIn('stream', kwargs)
            self.assertNotIn('filename', kwargs)

    @patch("ats_utilities.logger.setup.factory.getLogger")
    def test_create_default_bundle_configures_filename(self, mock_get_logger: MagicMock) -> None:
        mock_logger = MagicMock(spec=logging.Logger)
        mock_logger.hasHandlers.return_value = False
        mock_get_logger.return_value = mock_logger

        with patch("ats_utilities.logger.setup.factory.basicConfig") as mock_basic_config:
            bundle = LoggerBundleFactory.create_bundle({"log_file": "test_file.log"})
            mock_basic_config.assert_called_once()
            args, kwargs = mock_basic_config.call_args
            self.assertIn('filename', kwargs)
            self.assertNotIn('stream', kwargs)


    def test_get_version(self, *args: object) -> None:
        '''
            Tests get_version method.

            :exceptions: None.
        '''
        version = LoggerBundleFactory.get_version()
        self.assertIsInstance(version, str)


if __name__ == "__main__":
    unittest.main()
