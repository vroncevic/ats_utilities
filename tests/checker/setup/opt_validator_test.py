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
    Unit tests for CheckerBundleOptionsValidator class.
'''

from __future__ import annotations

import unittest
from collections.abc import Set

from ats_utilities.checker.setup.options import CheckerBundleOptions
from ats_utilities.checker.setup.opt_validator import CheckerBundleOptionsValidator
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError


class CheckerOptionsValidatorTest(unittest.TestCase):
    '''
        Defines class CheckerOptionsValidatorTest with attribute(s) and method(s).
        Tests CheckerBundleOptionsValidator component logic.
    '''

    def test_validate_valid_empty(self) -> None:
        options = CheckerBundleOptions()
        CheckerBundleOptionsValidator.validate(options)
        self.assertTrue(CheckerBundleOptionsValidator.is_valid(options))

    def test_validate_valid_full(self) -> None:
        options = CheckerBundleOptions(
            separator="-",
            abstract_types={"MySet": Set},
            stack_index_caller=3,
            messages_provider={"err": "text"}
        )
        CheckerBundleOptionsValidator.validate(options)
        self.assertTrue(CheckerBundleOptionsValidator.is_valid(options))

    def test_validate_invalid_none(self) -> None:
        with self.assertRaises(ATSValueError):
            CheckerBundleOptionsValidator.validate(None)  # type: ignore
        self.assertFalse(CheckerBundleOptionsValidator.is_valid(None))

    def test_validate_invalid_type(self) -> None:
        with self.assertRaises(ATSTypeError):
            CheckerBundleOptionsValidator.validate("not_a_mapping")  # type: ignore
        self.assertFalse(CheckerBundleOptionsValidator.is_valid("not_a_mapping"))

    def test_validate_invalid_option_types(self) -> None:
        with self.assertRaises(ATSTypeError):
            CheckerBundleOptionsValidator.validate(CheckerBundleOptions(separator=123))  # type: ignore

        with self.assertRaises(ATSTypeError):
            CheckerBundleOptionsValidator.validate(CheckerBundleOptions(stack_index_caller="invalid"))  # type: ignore
        self.assertFalse(CheckerBundleOptionsValidator.is_valid(CheckerBundleOptions(stack_index_caller="invalid")))


if __name__ == "__main__":
    unittest.main()
