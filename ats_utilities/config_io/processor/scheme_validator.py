# -*- coding: UTF-8 -*-

'''
Module
    scheme_validator.py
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
    Defines the SchemeValidator class for validating parsed configuration
    structures against configuration schemes.
'''

from __future__ import annotations

from collections.abc import Mapping
from configparser import ConfigParser
from xml.etree.ElementTree import Element

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class SchemeValidator:
    '''
        Defines the SchemeValidator class with validation methods.
        Validates parsed configuration data against expected scheme mappings.

        It defines:

            :methods:
                | validate_flat - Validates flat mapping data against a scheme.
                | validate_ini - Validates a ConfigParser instance against a scheme.
                | validate_xml - Validates an XML Element tree against a scheme.
    '''

    @classmethod
    def validate_flat(
        cls, data: Mapping[str, object], scheme: Mapping[str, str]
    ) -> bool:
        '''
            Validates flat mapping data against a scheme.

            :param data: The parsed configuration mapping.
            :param scheme: The expected configuration scheme mapping.
            :return: True if valid, otherwise False.
            :exceptions: None.
        '''
        if not scheme:
            return True

        if not isinstance(data, Mapping):
            return False

        return all(expected_key in data for expected_key in scheme)

    @classmethod
    def validate_ini(
        cls, config: ConfigParser, scheme: Mapping[str, str]
    ) -> bool:
        '''
            Validates a ConfigParser instance against a scheme.

            :param config: The parsed INI configuration.
            :param scheme: The expected configuration scheme mapping.
            :return: True if valid, otherwise False.
            :exceptions: None.
        '''
        if not scheme:
            return True

        for key, section in scheme.items():
            if section:
                if not config.has_section(section) or not config.has_option(section, key):
                    return False
            else:
                if not any(config.has_option(sec, key) for sec in config.sections()):
                    return False

        return True

    @classmethod
    def validate_xml(
        cls, root: Element, scheme: Mapping[str, str]
    ) -> bool:
        '''
            Validates an XML Element tree against a scheme.

            :param root: The parsed XML root Element.
            :param scheme: The expected configuration scheme mapping.
            :return: True if valid, otherwise False.
            :exceptions: None.
        '''
        if not scheme:
            return True

        for key, parent in scheme.items():
            if key == '__root__':
                continue

            xpath_query: str = f'./{parent}/{key}' if parent else f'./{key}'

            if root.find(xpath_query) is None:
                return False

        return True
