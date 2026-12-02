# -*- coding: UTF-8 -*-

'''
Module
    factory_test.py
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
    Unit tests for CheckerBundleFactory class.
'''

from __future__ import annotations

import unittest
from collections.abc import Set

from ats_utilities.checker.setup.bundle import CheckerBundle
from ats_utilities.checker.setup.factory import CheckerBundleFactory
from ats_utilities.checker.setup.options import CheckerBundleOptions
from ats_utilities.checker.context.engine import ContextProvider
from ats_utilities.checker.format.engine import FormatValidator
from ats_utilities.checker.reporter.engine import CheckReporter
from ats_utilities.checker.type.engine import TypeValidator
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError


class FactoryTest(unittest.TestCase):
    '''
        Defines class FactoryTest with attribute(s) and method(s).
        Tests CheckerBundleFactory static factory logic.
    '''

    def test_create_default_bundle(self) -> None:
        bundle = CheckerBundleFactory.create_bundle()
        self.assertIsInstance(bundle, CheckerBundle)
        self.assertIsInstance(bundle.format_validator, FormatValidator)
        self.assertIsInstance(bundle.type_validator, TypeValidator)
        self.assertIsInstance(bundle.context_provider, ContextProvider)
        self.assertIsInstance(bundle.check_reporter, CheckReporter)

    def test_create_bundle_with_options(self) -> None:
        options = CheckerBundleOptions(
            separator="-",
            abstract_types={"MySet": Set},
            stack_index_caller=4,
            messages_provider={"some": "msg"}
        )
        bundle = CheckerBundleFactory.create_bundle(options)
        self.assertIsInstance(bundle, CheckerBundle)
        self.assertEqual(bundle.format_validator._separator, "-")
        self.assertIn("MySet", bundle.type_validator._abstract_types)
        self.assertEqual(bundle.context_provider._stack_index_caller, 4)
        self.assertEqual(bundle.check_reporter._message_provider, {"some": "msg"})

    def test_create_bundle_invalid_options(self) -> None:
        with self.assertRaises(ATSTypeError):
            CheckerBundleFactory.create_bundle("invalid")  # type: ignore

        with self.assertRaises(ATSTypeError):
            CheckerBundleFactory.create_bundle(CheckerBundleOptions(separator=123))  # type: ignore


    def test_get_version(self, *args: object) -> None:
        '''
            Tests get_version method.

            :exceptions: None.
        '''
        version = CheckerBundleFactory.get_version()
        self.assertIsInstance(version, str)


if __name__ == "__main__":
    unittest.main()
