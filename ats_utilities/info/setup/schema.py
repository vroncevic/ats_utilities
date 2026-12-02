# -*- coding: UTF-8 -*-

'''
Module
    schema.py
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
    Defines the InfoSchema class with method(s).
    Provides schema rules and field mappings for info configuration keys.
'''

from __future__ import annotations

from types import MappingProxyType
from typing import ClassVar

from ats_utilities.info.setup.keys import InfoBundleKeys
from ats_utilities.validation.check_value import not_none, not_satisfied

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoSchema:
    '''
        Defines the InfoSchema class with method(s).
        Provides schema rules and field mappings for info configuration keys.

        It defines:

            :attributes:
                | REQUIRED_KEYS - Tuple of required configuration keys.
                | OPTIONAL_KEYS - Tuple of optional configuration keys.
                | KEY_TO_FIELD - Immutable mapping of config keys to InfoData field names.
            :methods:
                | get_config_keys - Returns all registered configuration keys.
                | get_required_config_keys - Returns all required configuration keys.
                | is_optional_config_key - Checks whether a key is optional.
                | get_field_name - Returns the InfoData field name for a config key.
                | get_config_keys_to_field_names - Returns mapping of config keys to field names.
    '''

    REQUIRED_KEYS: ClassVar[tuple[str, ...]] = (
        InfoBundleKeys.ATS_NAME,
        InfoBundleKeys.ATS_VERSION,
        InfoBundleKeys.ATS_BUILD_DATE,
        InfoBundleKeys.ATS_LICENCE
    )

    OPTIONAL_KEYS: ClassVar[tuple[str, ...]] = (
        InfoBundleKeys.ATS_REPOSITORY,
        InfoBundleKeys.ATS_ORGANIZATION,
        InfoBundleKeys.ATS_USE_GITHUB_INFRASTRUCTURE,
        InfoBundleKeys.ATS_LOGO_PATH,
        InfoBundleKeys.ATS_LOG_FILE,
        InfoBundleKeys.ATS_INFO_OK
    )

    ALL_KEYS: ClassVar[tuple[str, ...]] = REQUIRED_KEYS + OPTIONAL_KEYS
    OPTIONAL_KEYS_SET: ClassVar[frozenset[str]] = frozenset(OPTIONAL_KEYS)

    KEY_TO_FIELD: ClassVar[MappingProxyType[str, str]] = MappingProxyType({
        InfoBundleKeys.ATS_NAME: 'name',
        InfoBundleKeys.ATS_VERSION: 'version',
        InfoBundleKeys.ATS_BUILD_DATE: 'build_date',
        InfoBundleKeys.ATS_LICENCE: 'licence',
        InfoBundleKeys.ATS_REPOSITORY: 'repository',
        InfoBundleKeys.ATS_ORGANIZATION: 'organization',
        InfoBundleKeys.ATS_USE_GITHUB_INFRASTRUCTURE: 'use_github',
        InfoBundleKeys.ATS_LOGO_PATH: 'logo',
        InfoBundleKeys.ATS_LOG_FILE: 'log_file',
        InfoBundleKeys.ATS_INFO_OK: 'info_ok'
    })

    @classmethod
    def get_config_keys(cls) -> tuple[str, ...]:
        '''
            Returns all registered information configuration keys.

            :return: Tuple of all registered configuration keys.
            :exceptions: None.
        '''
        return cls.ALL_KEYS

    @classmethod
    def get_required_config_keys(cls) -> tuple[str, ...]:
        '''
            Returns all required information configuration keys.

            :return: Tuple of required configuration keys.
            :exceptions: None.
        '''
        return cls.REQUIRED_KEYS

    @classmethod
    def is_optional_config_key(cls, name: str) -> bool:
        '''
            Checks whether the given key name is an optional configuration key.

            :param name: The configuration key name to check.
            :return: True if optional, False otherwise.
            :exceptions: None.
        '''
        return name in cls.OPTIONAL_KEYS_SET

    @classmethod
    def get_field_name(cls, config_key: str) -> str:
        '''
            Returns the InfoData field name corresponding to a configuration key.

            :param config_key: The configuration key.
            :return: The corresponding InfoData field name.
            :exceptions:
                | ATSValueError: Configuration key must be provided and registered.
        '''
        ctx: str = 'info_schema::get_field_name(...)'
        not_none(config_key, ctx, 'the configuration key must be provided')
        not_satisfied(config_key not in cls.KEY_TO_FIELD, ctx, f'unknown configuration key: {config_key}')
        return cls.KEY_TO_FIELD[config_key]

    @classmethod
    def get_config_keys_to_field_names(cls) -> MappingProxyType[str, str]:
        '''
            Returns the immutable mapping of configuration keys to InfoData field names.

            :return: Mapping of configuration keys to field names.
            :exceptions: None.
        '''
        return cls.KEY_TO_FIELD
