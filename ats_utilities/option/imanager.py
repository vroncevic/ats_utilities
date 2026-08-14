# -*- coding: UTF-8 -*-

'''
Module
    imanager.py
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
    Defines the IOptionManager abstract class with method(s).
    Provides an interface for option parsing.
'''

from __future__ import annotations

from typing import Protocol, runtime_checkable

from ats_utilities.option.ioption_configurator import IOptionConfigurator
from ats_utilities.option.ioption_parser import IOptionParser

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2026, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.7'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'

type CommandType = object
type NamespaceType = object
type ArgsType = object
type ParsedCommandType = object


@runtime_checkable
class IOptionManager[
    ConfigType,
    ContextEnvironment,
    Strategy,
    CommandType,
    NamespaceType,
    ArgsType,
    ParsedCommandType
](
    IOptionConfigurator[CommandType],
    IOptionParser[NamespaceType, ArgsType, ParsedCommandType],
    Protocol
):
    '''
        Defines the IOptionManager abstract class with method(s).
        Provides an interface for option parsing.

        It defines:

            :methods:
                | get_bundle - Gets current option configuration bundle.
                | update_bundle - Updates option configuration bundle.
                | get_context - Returns the context.
                | strategy - Returns the parser strategy.
                | is_initialized - Checks if option manager is initialized.
                | __str__ - Returns the option manager as a string representation.
    '''

    def get_bundle(self) -> ConfigType:
        '''
            Gets current option configuration bundle.

            :return: The option configuration bundle.
        '''

    def update_bundle(self, bundle: ConfigType) -> bool:
        '''
            Updates option configuration bundle.

            :param bundle: The option configuration bundle.
            :return: True if option configuration bundle is updated successfully.
        '''

    def get_context(self) -> ContextEnvironment:
        '''
            Returns the context.

            :return: The context.
        '''

    @property
    def strategy(self) -> Strategy:
        '''
            Returns the parser strategy.

            :return: The parser strategy.
        '''

    def is_initialized(self) -> bool:
        '''
            Checks if option manager is initialized.

            :return: True if successful, otherwise False.
        '''

    def __str__(self) -> str:
        '''
            Returns the option manager as a string representation.

            :return: The Option manager as a string representation.
        '''
