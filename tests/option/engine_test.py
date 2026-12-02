# -*- coding: UTF-8 -*-

'''
Module
    engine_test.py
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
    Defines unit tests for OptionManager class.
'''

from __future__ import annotations

from unittest import TestCase, main
from unittest.mock import MagicMock

from ats_utilities.context.factory import ContextBundleFactory
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.option.engine import OptionManager
from ats_utilities.option.setup.bundle import OptionBundle
from ats_utilities.option.strategy.iparser_strategy import IParserStrategy

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class EngineTest(TestCase):
    '''
        Defines class EngineTest with method(s).
        Tests OptionManager lifecycle and strategy exposure.
    '''

    def test_init_valid(self) -> None:
        '''
            Tests valid OptionManager initialization.

            :exceptions: None.
        '''
        mock_strategy = MagicMock(spec=IParserStrategy)
        context_bundle = ContextBundleFactory.create_bundle()
        bundle = OptionBundle(strategy=mock_strategy, context_bundle=context_bundle)
        manager = OptionManager(bundle)
        self.assertTrue(manager.is_initialized())
        self.assertIs(manager.get_bundle(), bundle)
        self.assertIs(manager.strategy, mock_strategy)

    def test_init_invalid(self) -> None:
        '''
            Tests invalid OptionManager initialization raises errors.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            OptionManager(None)  # type: ignore
        with self.assertRaises(ATSTypeError):
            OptionManager('invalid')  # type: ignore

    def test_update_bundle(self) -> None:
        '''
            Tests atomic bundle update and preservation on invalid bundle.

            :exceptions: None.
        '''
        mock_strategy_1 = MagicMock(spec=IParserStrategy)
        mock_strategy_2 = MagicMock(spec=IParserStrategy)
        context_bundle = ContextBundleFactory.create_bundle()
        bundle_1 = OptionBundle(strategy=mock_strategy_1, context_bundle=context_bundle)
        bundle_2 = OptionBundle(strategy=mock_strategy_2, context_bundle=context_bundle)

        manager = OptionManager(bundle_1)
        self.assertTrue(manager.update_bundle(bundle_2))
        self.assertIs(manager.get_bundle(), bundle_2)
        self.assertIs(manager.strategy, mock_strategy_2)

        self.assertFalse(manager.update_bundle('invalid'))  # type: ignore
        self.assertTrue(manager.is_initialized())
        self.assertIs(manager.get_bundle(), bundle_2)

    def test_str(self) -> None:
        '''
            Tests __str__ representation.

            :exceptions: None.
        '''
        mock_strategy = MagicMock(spec=IParserStrategy)
        context_bundle = ContextBundleFactory.create_bundle()
        bundle = OptionBundle(strategy=mock_strategy, context_bundle=context_bundle)
        manager = OptionManager(bundle)
        self.assertIn('OptionManager', str(manager))


if __name__ == '__main__':
    main()
