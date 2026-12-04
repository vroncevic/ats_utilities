# -*- coding: UTF-8 -*-

'''
Module
    imanager_test.py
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
    Unit tests for IOptionManager protocol interface using unittest.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.option.imanager import IOptionManager

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class ConcreteOptionManager:
    '''Mock implementation of IOptionManager protocol.'''

    def __init__(self, bundle: object, strategy: object) -> None:
        self._bundle = bundle
        self._strategy = strategy

    def get_bundle(self) -> object:
        return self._bundle

    def update_bundle(self, bundle: object) -> bool:
        self._bundle = bundle
        return True

    @property
    def strategy(self) -> object:
        return self._strategy

    def is_initialized(self) -> bool:
        return bool(self._bundle)

    def __str__(self) -> str:
        return 'ConcreteOptionManager'


class IncompleteOptionManager:
    '''Incomplete mock missing IOptionManager methods.'''

    def get_bundle(self) -> object:
        return {}


class TestIOptionManager(TestCase):
    '''Test suite for IOptionManager protocol.'''

    def test_protocol_conformance(self) -> None:
        '''
            Tests valid and invalid conformance with IOptionManager.

            :exceptions: None.
        '''
        manager = ConcreteOptionManager({'k': 'v'}, 'strategy')
        self.assertIsInstance(manager, IOptionManager)
        self.assertNotIsInstance(IncompleteOptionManager(), IOptionManager)
        self.assertEqual(manager.get_bundle(), {'k': 'v'})
        self.assertEqual(manager.strategy, 'strategy')
        self.assertTrue(manager.is_initialized())
        self.assertTrue(manager.update_bundle({'k': 'v2'}))
        self.assertEqual(str(manager), 'ConcreteOptionManager')


if __name__ == '__main__':
    main()
