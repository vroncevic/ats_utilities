# -*- coding: UTF-8 -*-

'''
Module
    ischema.py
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
    Defines the IInfoSchema protocol interface.
'''

from __future__ import annotations

from types import MappingProxyType
from typing import Protocol, runtime_checkable

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


@runtime_checkable
class IInfoSchema(Protocol):
    '''
        Defines the IInfoSchema protocol interface for info configuration schema.

        It defines:

            :methods:
                | get_config_keys - Returns all registered configuration keys.
                | get_required_config_keys - Returns all required configuration keys.
                | is_optional_config_key - Checks whether a key is optional.
                | get_field_name - Returns the InfoData field name for a config key.
                | get_config_keys_to_field_names - Returns mapping of config keys to field names.
    '''

    @classmethod
    def get_config_keys(cls) -> tuple[str, ...]:
        '''
            Returns all registered information configuration keys.

            :return: Tuple of all registered configuration keys.
        '''

    @classmethod
    def get_required_config_keys(cls) -> tuple[str, ...]:
        '''
            Returns all required information configuration keys.

            :return: Tuple of required configuration keys.
        '''

    @classmethod
    def is_optional_config_key(cls, name: str) -> bool:
        '''
            Checks whether the given key name is an optional configuration key.

            :param name: The configuration key name to check.
            :return: True if optional, False otherwise.
        '''

    @classmethod
    def get_field_name(cls, config_key: str) -> str:
        '''
            Returns the InfoData field name corresponding to a configuration key.

            :param config_key: The configuration key.
            :return: The corresponding InfoData field name.
        '''

    @classmethod
    def get_config_keys_to_field_names(cls) -> MappingProxyType[str, str]:
        '''
            Returns the immutable mapping of configuration keys to InfoData field names.

            :return: Mapping of configuration keys to field names.
        '''
