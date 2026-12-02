# -*- coding: UTF-8 -*-

'''
Module
    opt_validator_test.py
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
    Unit tests for GeneratorBundleOptionsValidator class.
'''

from __future__ import annotations

import unittest
from unittest.mock import MagicMock, patch

from ats_utilities.generation.setup.options import GeneratorBundleOptions
from ats_utilities.generation.setup.opt_validator import GeneratorBundleOptionsValidator
from ats_utilities.context.bundle import ContextBundle
from ats_utilities.checker.ichecker import IChecker
from ats_utilities.logger.ilogger import ILogger
from ats_utilities.reporter.ireporter import IReporter
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError


class GeneratorOptionsValidatorTest(unittest.TestCase):
    '''
        Defines class GeneratorOptionsValidatorTest with attribute(s) and method(s).
        Tests GeneratorBundleOptionsValidator component logic.
    '''

    def setUp(self) -> None:
        self.mock_context = MagicMock(spec=ContextBundle)
        self.mock_context.checker = MagicMock(spec=IChecker)
        self.mock_context.logger = MagicMock(spec=ILogger)
        self.mock_context.reporter = MagicMock(spec=IReporter)
        self.mock_context.verbose = True

    def test_validate_valid(self) -> None:
        options = GeneratorBundleOptions(context_bundle=self.mock_context)
        GeneratorBundleOptionsValidator.validate(options)
        self.assertTrue(GeneratorBundleOptionsValidator.is_valid(options))

    def test_validate_invalid_none(self) -> None:
        with self.assertRaises(ATSValueError):
            GeneratorBundleOptionsValidator.validate(None)  # type: ignore
        self.assertFalse(GeneratorBundleOptionsValidator.is_valid(None))

    def test_validate_invalid_type(self) -> None:
        with self.assertRaises(ATSTypeError):
            GeneratorBundleOptionsValidator.validate("invalid")  # type: ignore
        self.assertFalse(GeneratorBundleOptionsValidator.is_valid("invalid"))

    def test_validate_invalid_option_types(self) -> None:
        options = GeneratorBundleOptions(context_bundle="invalid")  # type: ignore
        with self.assertRaises(ATSTypeError):
            GeneratorBundleOptionsValidator.validate(options)
        self.assertFalse(GeneratorBundleOptionsValidator.is_valid(options))

    @patch("ats_utilities.generation.setup.opt_validator.GeneratorBundleKeys.get_option_to_type")
    def test_validate_additional_options(self, mock_get_opt_to_type: MagicMock) -> None:
        from types import MappingProxyType
        mock_get_opt_to_type.return_value = MappingProxyType({
            "context_bundle": ContextBundle,
            "dummy_opt": str
        })
        
        # When dummy_opt is None
        options_none = GeneratorBundleOptions(context_bundle=self.mock_context)
        options_none["dummy_opt"] = None  # type: ignore
        GeneratorBundleOptionsValidator.validate(options_none)
        
        # When dummy_opt is not None (and matches type)
        options_val = GeneratorBundleOptions(context_bundle=self.mock_context)
        options_val["dummy_opt"] = "hello"  # type: ignore
        GeneratorBundleOptionsValidator.validate(options_val)

        # When dummy_opt has wrong type
        options_bad = GeneratorBundleOptions(context_bundle=self.mock_context)
        options_bad["dummy_opt"] = 123  # type: ignore
        with self.assertRaises(ATSTypeError):
            GeneratorBundleOptionsValidator.validate(options_bad)
        self.assertFalse(GeneratorBundleOptionsValidator.is_valid(options_bad))


if __name__ == "__main__":
    unittest.main()
