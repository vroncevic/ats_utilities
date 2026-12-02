# -*- coding: UTF-8 -*-

'''
Module
    validator_test.py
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
    Unit tests for CheckerBundleValidator class.
'''

from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from ats_utilities.checker.setup.bundle import CheckerBundle
from ats_utilities.checker.setup.validator import CheckerBundleValidator
from ats_utilities.checker.context.icontext_provider import IContextProvider
from ats_utilities.checker.format.iformat_validator import IFormatValidator
from ats_utilities.checker.reporter.icheck_reporter import ICheckReporter
from ats_utilities.checker.type.itype_validator import ITypeValidator
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError


class ValidatorTest(unittest.TestCase):
    '''
        Defines class ValidatorTest with attribute(s) and method(s).
        Tests CheckerBundleValidator logic.
    '''

    def test_validation_valid(self) -> None:
        mock_format = MagicMock(spec=IFormatValidator)
        mock_type = MagicMock(spec=ITypeValidator)
        mock_context = MagicMock(spec=IContextProvider)
        mock_reporter = MagicMock(spec=ICheckReporter)

        bundle = CheckerBundle(
            format_validator=mock_format,
            type_validator=mock_type,
            context_provider=mock_context,
            check_reporter=mock_reporter
        )
        CheckerBundleValidator.validate(bundle)
        self.assertTrue(CheckerBundleValidator.is_valid(bundle))

    def test_validation_invalid_none(self) -> None:
        with self.assertRaises(ATSValueError):
            CheckerBundleValidator.validate(None)  # type: ignore

        mock_format = MagicMock(spec=IFormatValidator)
        mock_type = MagicMock(spec=ITypeValidator)
        mock_context = MagicMock(spec=IContextProvider)
        mock_reporter = MagicMock(spec=ICheckReporter)

        with self.assertRaises(ATSValueError):
            bundle = CheckerBundle(
                format_validator=None,  # type: ignore
                type_validator=mock_type,
                context_provider=mock_context,
                check_reporter=mock_reporter
            )
            CheckerBundleValidator.validate(bundle)

        with self.assertRaises(ATSValueError):
            bundle = CheckerBundle(
                format_validator=mock_format,
                type_validator=None,  # type: ignore
                context_provider=mock_context,
                check_reporter=mock_reporter
            )
            CheckerBundleValidator.validate(bundle)

        with self.assertRaises(ATSValueError):
            bundle = CheckerBundle(
                format_validator=mock_format,
                type_validator=mock_type,
                context_provider=None,  # type: ignore
                check_reporter=mock_reporter
            )
            CheckerBundleValidator.validate(bundle)

        with self.assertRaises(ATSValueError):
            bundle = CheckerBundle(
                format_validator=mock_format,
                type_validator=mock_type,
                context_provider=mock_context,
                check_reporter=None  # type: ignore
            )
            CheckerBundleValidator.validate(bundle)
        self.assertFalse(CheckerBundleValidator.is_valid(bundle))

    def test_validation_invalid_type(self) -> None:
        with self.assertRaises(ATSTypeError):
            CheckerBundleValidator.validate("invalid")  # type: ignore

        mock_format = MagicMock(spec=IFormatValidator)
        mock_type = MagicMock(spec=ITypeValidator)
        mock_context = MagicMock(spec=IContextProvider)
        mock_reporter = MagicMock(spec=ICheckReporter)

        with self.assertRaises(ATSTypeError):
            bundle = CheckerBundle(
                format_validator="invalid",  # type: ignore
                type_validator=mock_type,
                context_provider=mock_context,
                check_reporter=mock_reporter
            )
            CheckerBundleValidator.validate(bundle)

        with self.assertRaises(ATSTypeError):
            bundle = CheckerBundle(
                format_validator=mock_format,
                type_validator="invalid",  # type: ignore
                context_provider=mock_context,
                check_reporter=mock_reporter
            )
            CheckerBundleValidator.validate(bundle)

        with self.assertRaises(ATSTypeError):
            bundle = CheckerBundle(
                format_validator=mock_format,
                type_validator=mock_type,
                context_provider="invalid",  # type: ignore
                check_reporter=mock_reporter
            )
            CheckerBundleValidator.validate(bundle)

        with self.assertRaises(ATSTypeError):
            bundle = CheckerBundle(
                format_validator=mock_format,
                type_validator=mock_type,
                context_provider=mock_context,
                check_reporter="invalid"  # type: ignore
            )
            CheckerBundleValidator.validate(bundle)
        self.assertFalse(CheckerBundleValidator.is_valid(bundle))


if __name__ == "__main__":
    unittest.main()
