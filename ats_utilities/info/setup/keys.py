# -*- coding: UTF-8 -*-

'''
Module
    keys.py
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
    Defines the InfoBundleKeys class with attribute(s) and method(s).
    Provides constants for information keys required for setup and configuration.
'''

from __future__ import annotations

from collections.abc import Mapping
from types import MappingProxyType
from typing import ClassVar

from ats_utilities.context.bundle import ContextBundle
from ats_utilities.info.data import InfoData

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleKeys:
    '''
        Defines the InfoBundleKeys class with attribute(s) and method(s).
        Provides constants for information keys required for setup and configuration.

        It defines:

            :attributes:
                | DEPENDENCY_DATA - The key for InfoData in the info bundle.
                | DEPENDENCY_CONTEXT_BUNDLE - The key for context bundle in the info bundle.
                | OPTION_INFO - The key for info mapping in bundle options.
                | OPTION_CONTEXT_BUNDLE - The key for context bundle in bundle options.
                | ATS_NAME - The config key for application/tool/script name.
                | ATS_VERSION - The config key for version.
                | ATS_BUILD_DATE - The config key for build date.
                | ATS_LICENCE - The config key for licence.
                | ATS_REPOSITORY - The config key for repository.
                | ATS_ORGANIZATION - The config key for organization.
                | ATS_USE_GITHUB_INFRASTRUCTURE - The config key for GitHub infrastructure flag.
                | ATS_LOGO_PATH - The config key for logo path.
                | ATS_LOG_FILE - The config key for log file path.
                | ATS_INFO_OK - The config key for info validity flag.
            :methods:
                | get_dependency_to_type - Returns the mapping of info bundle dependencies to their types.
                | get_option_to_type - Returns the mapping of info bundle options to their types.
    '''

    # Dependency Keys
    DEPENDENCY_DATA: ClassVar[str] = 'data'
    DEPENDENCY_CONTEXT_BUNDLE: ClassVar[str] = 'context_bundle'

    # Option Keys
    OPTION_INFO: ClassVar[str] = 'info'
    OPTION_CONTEXT_BUNDLE: ClassVar[str] = 'context_bundle'

    # Information Keys
    ATS_NAME: ClassVar[str] = 'ats_name'
    ATS_VERSION: ClassVar[str] = 'ats_version'
    ATS_BUILD_DATE: ClassVar[str] = 'ats_build_date'
    ATS_LICENCE: ClassVar[str] = 'ats_licence'
    ATS_REPOSITORY: ClassVar[str] = 'ats_repository'
    ATS_ORGANIZATION: ClassVar[str] = 'ats_organization'
    ATS_USE_GITHUB_INFRASTRUCTURE: ClassVar[str] = 'ats_use_github_infrastructure'
    ATS_LOGO_PATH: ClassVar[str] = 'ats_logo_path'
    ATS_LOG_FILE: ClassVar[str] = 'ats_log_file'
    ATS_INFO_OK: ClassVar[str] = 'ats_info_ok'

    _DEPENDENCY_TO_TYPE: ClassVar[MappingProxyType[str, type]] = MappingProxyType({
        DEPENDENCY_DATA: InfoData,
        DEPENDENCY_CONTEXT_BUNDLE: ContextBundle
    })

    _OPTION_TO_TYPE: ClassVar[MappingProxyType[str, type]] = MappingProxyType({
        OPTION_INFO: Mapping[str, object],
        OPTION_CONTEXT_BUNDLE: ContextBundle
    })

    @classmethod
    def get_dependency_to_type(cls) -> MappingProxyType[str, type]:
        '''
            Returns the mapping of the info bundle dependencies to their types.

            :return: The mapping of the info bundle dependencies to their types.
            :exceptions: None.
        '''
        return cls._DEPENDENCY_TO_TYPE

    @classmethod
    def get_option_to_type(cls) -> MappingProxyType[str, type]:
        '''
            Returns the mapping of the info bundle options to their types.

            :return: The mapping of the info bundle options to their types.
            :exceptions: None.
        '''
        return cls._OPTION_TO_TYPE
