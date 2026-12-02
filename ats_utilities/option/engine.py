# -*- coding: UTF-8 -*-

'''
Module
    engine.py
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
    Defines the OptionManager class with attribute(s) and method(s).
    Creates an option parser manager backed by a pluggable IParserStrategy.
'''

from __future__ import annotations

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.option.setup.bundle import OptionBundle
from ats_utilities.option.setup.validator import OptionBundleValidator
from ats_utilities.option.strategy.iparser_strategy import IParserStrategy
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class OptionManager:
    '''
        Defines the OptionManager class with attribute(s) and method(s).
        Manages the OptionBundle lifecycle and exposes the active parser strategy.

        It defines:

            :attributes:
                | _is_initialized - Indicates if the option manager component is initialized.
                | _bundle - The immutable OptionBundle containing strategy and context.
            :methods:
                | __init__ - Initializes the OptionManager.
                | get_bundle - Gets current option configuration bundle.
                | update_bundle - Updates option configuration bundle.
                | strategy - Returns the active parser strategy.
                | is_initialized - Checks if the option manager component is initialized.
                | __str__ - Returns the option manager as a string representation.
    '''

    _is_initialized: bool
    _bundle: OptionBundle

    def __init__(self, own: OptionBundle) -> None:
        '''
            Initializes the OptionManager.

            :param own: The bundle with components for option manager.
            :exceptions:
                | ATSValueError: Option bundle must be provided and have proper values.
                | ATSTypeError:  Option bundle must be an instance of OptionBundle and its
                |                attributes must be instances of their respective types.
        '''
        self._is_initialized = False
        OptionBundleValidator.validate(own)
        self._bundle = own
        self._is_initialized = True

    def get_bundle(self) -> OptionBundle:
        '''
            Gets current option configuration bundle.

            :return: The option configuration bundle.
            :exceptions: None.
        '''
        return self._bundle

    def update_bundle(self, bundle: OptionBundle) -> bool:
        '''
            Updates option configuration bundle.

            :param bundle: The option configuration bundle.
            :return: True if option configuration bundle is updated successfully.
            :exceptions: None.
        '''
        try:
            OptionBundleValidator.validate(bundle)
            self._bundle = bundle
            self._is_initialized = True

            return True

        except (ATSValueError, ATSTypeError):
            return False

    @property
    def strategy(self) -> IParserStrategy:
        '''
            Returns the parser strategy.

            :return: The parser strategy.
            :exceptions: None.
        '''
        return self._bundle.strategy

    def is_initialized(self) -> bool:
        '''
            Checks if option parser component is initialized.

            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        return self._is_initialized

    def __str__(self) -> str:
        '''
            Returns the option manager as a string representation.

            :return: The Option manager as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
