# -*- coding: UTF-8 -*-

'''
Module
    ini_processor.py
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
    Defines the INIProcessor class with attribute(s) and method(s).
    Provides an API to process configuration in INI format.
    1th level of configuration loader/storer implementation.
'''

from __future__ import annotations

from copy import deepcopy
from collections.abc import Mapping
from configparser import ConfigParser, Error as ConfigParserError
from io import StringIO
from types import MappingProxyType

from ats_utilities.config_io.processor.scheme_validator import SchemeValidator
from ats_utilities.utils.reflection import to_str
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class INIProcessor:
    '''
        Defines the INIProcessor class with attribute(s) and method(s).
        Provides an API to process configuration in INI format.
        1th level of configuration loader/storer implementation.

        It defines:

            :attributes:
                | _config - The internal instance to store configuration data (default ConfigParser()).
                | _scheme - The mapping with configuration scheme (default: None).
            :methods:
                | __init__ - Initializes the INIProcessor.
                | deserialize - Loads and parses configuration from a raw source (string, stream, or lines).
                | serialize - Converts the internal configuration structure back to a formatted string representation.
                | update_data - Updates the internal configuration data and Validates the it against the scheme.
                | to_dict - Returns the parsed configuration as a flat or structured dictionary.
                | __str__ - Returns the INIProcessor instance as a string representation.

        INI Format Config Scheme
        ------------------------

        For INI configurations, the value in the ``scheme`` mapping **must** be 
        the section name under which the key (parameter) is located.

        .. code-block:: python

            scheme = {
                "ats_name": "ats_info",       # Maps to: [ats_info] -> ats_name
                "ats_version": "ats_info",    # Maps to: [ats_info] -> ats_version
                "hostname": "connection"      # Maps to: [connection] -> hostname
            }
    '''

    _config: ConfigParser
    _scheme: Mapping[str, str]

    def __init__(self, scheme: Mapping[str, str]) -> None:
        '''
            Initializes the INIProcessor.

            :param scheme: Mapping with configuration scheme.
            :exceptions:
                | ATSValueError: The scheme must be provided.
                | ATSTypeError:  The scheme must be a Mapping.
        '''
        ctx: str = 'ini_processor::init(...)'
        not_none(scheme, ctx, 'the scheme must be provided')
        istype(scheme, Mapping, ctx, 'the scheme must be a Mapping')
        self._config = ConfigParser()
        self._scheme = MappingProxyType(scheme)

    def deserialize(self, content: object) -> bool:
        '''
            Loads and parses configuration from a raw source (string, stream, or lines).

            :param content: The raw configuration data (str, stream, or sequence).
            :return: True if successful, otherwise False.
        '''
        try:
            if isinstance(content, str):
                self._config.read_string(content)
            else:
                self._config.read_file(content)

            return SchemeValidator.validate_ini(self._config, self._scheme)

        except (OSError, ConfigParserError):
            return False

    def serialize(self) -> str:
        '''
            Converts the internal configuration structure back to a formatted string representation.

            :return: The configuration content as a string.
        '''
        try:
            stream = StringIO()
            self._config.write(stream, space_around_delimiters=True)

            return stream.getvalue()

        except (OSError, ConfigParserError):
            return ''

    def update_data(self, new_data: Mapping[str, str]) -> bool:
        '''
            Updates the internal configuration data and Validates the it against the scheme.

            :param new_data: The mapping containing configuration keys and values.
            :return: True if successful, otherwise False.
        '''
        if not self._scheme:
            return False

        old_config = deepcopy(self._config)

        for key, value in new_data.items():
            section = self._scheme.get(key)

            if section:
                if not self._config.has_section(section):
                    self._config.add_section(section)

                self._config.set(section, key, str(value))
            else:
                if self._config.sections():
                    self._config.set(self._config.sections()[0], key, str(value))

        if not SchemeValidator.validate_ini(self._config, self._scheme):
            self._config = old_config

            return False

        return True

    def to_dict(self) -> dict[str, str]:
        '''
            Returns the parsed configuration as a flat or structured dictionary.

            :return: The dictionary with configuration information.
        '''
        if not self._config.sections():
            return {}

        if not self._scheme:
            first_section = self._config.sections()[0]
            return {k: str(v) for k, v in self._config.items(first_section)}

        result: dict[str, str] = {}
        for key, section in self._scheme.items():
            if section and self._config.has_section(section):
                result[key] = (
                    str(self._config.get(section, key))
                    if self._config.has_option(section, key)
                    else ''
                )
                continue

            result[key] = next(
                (
                    str(self._config.get(sec, key))
                    for sec in self._config.sections()
                    if self._config.has_option(sec, key)
                ),
                ''
            )

        return result

    def __str__(self) -> str:
        '''
            Returns the INIProcessor instance as a string representation.

            :return: The INIProcessor instance as a string representation.
        '''
        return to_str(self)
