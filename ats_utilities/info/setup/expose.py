# -*- coding: UTF-8 -*-

'''
Module
    expose.py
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
    Defines the InfoExpose class with method(s).
    Exposes helper methods to safely extract configuration properties.
'''

from __future__ import annotations

from collections.abc import Mapping

from ats_utilities.utils.dicts import is_present_key, is_present_required_key

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoExpose:
    '''
        Defines the InfoExpose class with method(s).
        Exposes helper methods to safely extract configuration properties.

        It defines:

            :methods:
                | get_required - Returns a required property value from config mapping.
                | get_optional - Returns an optional property value or default from config mapping.
    '''

    @classmethod
    def get_required(cls, config: Mapping[str, object], key: str) -> object:
        '''
            Returns a required property value from the configuration mapping.

            :param config: The configuration mapping.
            :param key: The configuration key to extract.
            :return: The value associated with key.
            :exceptions:
                | ATSValueError: The key is not present in config.
                | ATSTypeError:  Invalid config or key type.
        '''
        ctx: str = 'info_expose::get_required(...)'
        msg: str = f'the {key} key is not present in config'
        is_present_required_key(config, key, ctx, msg)
        return config.get(key)

    @classmethod
    def get_optional(cls, config: Mapping[str, object], key: str, default: object = None) -> object:
        '''
            Returns an optional property value from the configuration mapping.

            :param config: The configuration mapping.
            :param key: The configuration key to extract.
            :param default: Fallback value when key is absent (default: None).
            :return: The value associated with key, or default if absent.
            :exceptions:
                | ATSTypeError: Invalid config or key type.
        '''
        if is_present_key(config, key):
            return config.get(key)
        return default
