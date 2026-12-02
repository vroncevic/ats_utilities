# -*- coding: UTF-8 -*-

'''
Module
    proxy_validator_test.py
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
    Unit tests for mcheck and fcheck decorators in proxy_validator.py.
'''

from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from ats_utilities.checker.setup.factory import CheckerBundleFactory
from ats_utilities.checker.engine import Checker
from ats_utilities.checker.setup.types import CheckerErrorType
from ats_utilities.checker.proxy_validator import mcheck, fcheck
from ats_utilities.exceptions.ats_runtime_error import ATSRuntimeError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError


class DummyClass:
    def __init__(self, use_checker: bool = True) -> None:
        if use_checker:
            self._checker = Checker(CheckerBundleFactory.create_bundle())

    @mcheck([('str:name', None), ('int:value', None)])
    def my_method(self, name: str, value: int) -> str:
        return f"{name}-{value}"

    @mcheck([('str:name', None), ('int:nonexistent_param', None)])
    def method_unbound(self, name: str) -> str:
        return name


@mcheck([('str:name', None)])
def invalid_vcheck_free(name: str) -> str:
    return name


@mcheck([])
def invalid_vcheck_free_no_args() -> str:
    return "no_args"


_TEST_CHECKER = Checker(CheckerBundleFactory.create_bundle())


@fcheck([('str:name', None), ('int:value', None)], _TEST_CHECKER)
def my_helper(name: str, value: int) -> str:
    return f"{name}-{value}"


@fcheck([('str | None:name', None)], _TEST_CHECKER)
def my_optional_helper(name: str | None = None) -> str | None:
    return name


@fcheck([('str:name', None), ('int:nonexistent_param', None)], _TEST_CHECKER)
def helper_unbound(name: str) -> str:
    return name


class ProxyValidatorTest(unittest.TestCase):
    '''
        Defines class ProxyValidatorTest with attribute(s) and method(s).
        Tests mcheck and fcheck decorators logic.
    '''

    def test_vcheck_valid(self) -> None:
        obj = DummyClass()
        self.assertEqual(obj.my_method("test", 123), "test-123")

    def test_vcheck_invalid_type(self) -> None:
        obj = DummyClass()
        with self.assertRaises(ATSTypeError):
            obj.my_method(123, 123)  # type: ignore

        with self.assertRaises(ATSTypeError):
            obj.my_method("test", "not_int")  # type: ignore

    def test_vcheck_invalid_format(self) -> None:
        class BadSpecClass:
            def __init__(self) -> None:
                self._checker = Checker(CheckerBundleFactory.create_bundle())

            @mcheck([('invalid_format', None)])
            def bad_method(self, name: str) -> str:
                return name

        obj = BadSpecClass()
        with self.assertRaises(ATSValueError):
            obj.bad_method("test")

    def test_vcheck_non_class_method(self) -> None:
        with self.assertRaises(ATSRuntimeError):
            invalid_vcheck_free("test")

        with self.assertRaises(ATSRuntimeError):
            invalid_vcheck_free_no_args()

    def test_vcheck_missing_checker(self) -> None:
        obj = DummyClass(use_checker=False)
        with self.assertRaises(ATSRuntimeError):
            obj.my_method("test", 123)

    def test_vcheck_unbound_param(self) -> None:
        obj = DummyClass()
        # nonexistent_param spec will be skipped as it's not in actual_params_dict
        self.assertEqual(obj.method_unbound("test"), "test")

    def test_vcheck_required_param_none(self) -> None:
        obj = DummyClass()
        with self.assertRaises(ATSTypeError):
            obj.my_method("test", None)  # type: ignore

    def test_vcheck_mocked_format_error(self) -> None:
        obj = DummyClass()
        # Mock validates_parameters to return FORMAT_ERROR
        obj._checker.validates_parameters = MagicMock(
            return_value=("Mock format error", CheckerErrorType.FORMAT_ERROR)
        )
        with self.assertRaises(ATSValueError):
            obj.my_method("test", 123)

    def test_fcheck_valid(self) -> None:
        self.assertEqual(my_helper("test", 123), "test-123")

    def test_fcheck_invalid_type(self) -> None:
        with self.assertRaises(ATSTypeError):
            my_helper(123, 123)  # type: ignore

        with self.assertRaises(ATSTypeError):
            my_helper("test", "not_int")  # type: ignore

    def test_fcheck_invalid_format(self) -> None:
        @fcheck([('invalid_format', None)], _TEST_CHECKER)
        def bad_helper(name: str) -> str:
            return name

        with self.assertRaises(ATSValueError):
            bad_helper("test")

    def test_fcheck_optional(self) -> None:
        self.assertIsNone(my_optional_helper(None))
        self.assertEqual(my_optional_helper("test"), "test")
        with self.assertRaises(ATSTypeError):
            my_optional_helper(123)  # type: ignore

    def test_fcheck_unbound_param(self) -> None:
        self.assertEqual(helper_unbound("test"), "test")

    def test_fcheck_required_param_none(self) -> None:
        with self.assertRaises(ATSTypeError):
            my_helper("test", None)  # type: ignore

    def test_fcheck_mocked_format_error(self) -> None:
        checker = None
        for cell in (my_helper.__closure__ or []):
            if isinstance(cell.cell_contents, Checker):
                checker = cell.cell_contents
                break

        if checker is None:
            self.fail("Could not find Checker in my_helper closure")

        original_validates = checker.validates_parameters
        checker.validates_parameters = MagicMock(
            return_value=("Mock format error", CheckerErrorType.FORMAT_ERROR)
        )
        try:
            with self.assertRaises(ATSValueError):
                my_helper("test", 123)
        finally:
            checker.validates_parameters = original_validates

    def test_validate_specs_invalid_item_length(self) -> None:
        with self.assertRaises(ATSValueError):
            @fcheck([('str:name',)], _TEST_CHECKER)  # type: ignore
            def my_bad_func(name):
                pass

    def test_fcheck_optional_union_variants(self) -> None:
        '''
            Verifies optional union parsing handles 'None | str' and 'str|None'.

            :exceptions: None.
        '''
        @fcheck([('None | str:first', None), ('str|None:second', None)], _TEST_CHECKER)
        def helper_union(first: str | None = None, second: str | None = None) -> tuple[str | None, str | None]:
            return first, second

        self.assertEqual(helper_union(None, None), (None, None))
        self.assertEqual(helper_union('a', 'b'), ('a', 'b'))
        with self.assertRaises(ATSTypeError):
            helper_union(123, 'b')  # type: ignore

    def test_fcheck_missing_checker(self) -> None:
        '''
            Verifies fcheck requires an explicit IChecker instance.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            fcheck([('str:name', None)], None)  # type: ignore
        with self.assertRaises(ATSTypeError):
            fcheck([('str:name', None)], 'not_a_checker')  # type: ignore


if __name__ == "__main__":
    unittest.main()
