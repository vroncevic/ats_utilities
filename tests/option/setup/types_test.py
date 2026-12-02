# -*- coding: UTF-8 -*-

'''
Module
    types_test.py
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
    Unit tests for option parsing type aliases.
'''

from __future__ import annotations

from argparse import Namespace
from types import MappingProxyType, SimpleNamespace
from unittest import TestCase, main

from ats_utilities.option.setup.types import (
    KnownArgs, OptArgs, OptionNamespace, ParsedCommand
)

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class TypesTest(TestCase):
    '''
        Defines class TypesTest with attribute(s) and method(s).
        Tests option parsing type aliases.

        It defines:

            :methods:
                | test_option_namespace_alias - Verifies OptionNamespace accepts Namespace and SimpleNamespace.
                | test_type_aliases - Verifies OptArgs, KnownArgs, and ParsedCommand aliases.
    '''

    def test_option_namespace_alias(self) -> None:
        '''
            Verifies OptionNamespace accepts argparse.Namespace and types.SimpleNamespace.

            :exceptions: None.
        '''
        arg_ns: OptionNamespace = Namespace(arg1='val1', arg2=123)
        simple_ns: OptionNamespace = SimpleNamespace(flag=True)

        self.assertEqual(vars(arg_ns), {'arg1': 'val1', 'arg2': 123})
        self.assertEqual(vars(simple_ns), {'flag': True})
        self.assertIsInstance(arg_ns, OptionNamespace.__value__)
        self.assertIsInstance(simple_ns, OptionNamespace.__value__)
        self.assertNotIsInstance(42, OptionNamespace.__value__)

    def test_type_aliases(self) -> None:
        '''
            Verifies OptArgs, KnownArgs, and ParsedCommand type aliases.

            :exceptions: None.
        '''
        opt_args: OptArgs = ['--verbose']
        ns: OptionNamespace = Namespace(verbose=True)
        known: KnownArgs = (ns, ['--extra'])
        parsed: ParsedCommand = ('build', MappingProxyType({'verbose': True}))

        self.assertEqual(opt_args, ['--verbose'])
        self.assertEqual(known[1], ['--extra'])
        self.assertEqual(parsed[0], 'build')
        self.assertTrue(parsed[1]['verbose'])


if __name__ == '__main__':
    main()
