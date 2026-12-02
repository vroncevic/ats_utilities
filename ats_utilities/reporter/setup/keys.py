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
    Runtime components and interface constraints for the reporter bundle.
'''

from __future__ import annotations

from collections.abc import Mapping
from typing import ClassVar
from types import MappingProxyType

from ats_utilities.checker.ichecker import IChecker
from ats_utilities.checker.setup.options import CheckerBundleOptions
from ats_utilities.reporter.theme.iconsole_theme import IConsoleTheme
from ats_utilities.logger.ilogger import ILogger
from ats_utilities.logger.setup.options import LoggerBundleOptions

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class ReporterBundleKeys:
    '''
        Runtime components and interface constraints for the reporter bundle.

        It defines:

            :attributes:
                | DEPENDENCY_CHECKER - The Checker interface constant for the reporter bundle.
                | DEPENDENCY_THEME - The Theme interface constant for the reporter bundle.
                | DEPENDENCY_LOGGER - The Logger interface constant for the reporter bundle.
                | OPTION_CHECKER - The Checker options constant for the reporter bundle.
                | OPTION_THEME - The Theme options constant for the reporter bundle.
                | OPTION_LOGGER - The Logger options constant for the reporter bundle.
            :methods:
                | get_dependency_to_type - Returns the mapping of the reporter bundle dependencies to their types.
                | get_option_to_type - Returns the mapping of the reporter bundle options to their types.
    '''

    # Dependency Keys
    DEPENDENCY_CHECKER: ClassVar[str] = 'checker'
    DEPENDENCY_THEME: ClassVar[str] = 'theme'
    DEPENDENCY_LOGGER: ClassVar[str] = 'logger'

    # Option Keys
    OPTION_CHECKER: ClassVar[str] = 'checker'
    OPTION_THEME: ClassVar[str] = 'theme'
    OPTION_LOGGER: ClassVar[str] = 'logger'

    _DEPENDENCY_TO_TYPE: ClassVar[MappingProxyType[str, type]] = MappingProxyType({
        DEPENDENCY_CHECKER: IChecker,
        DEPENDENCY_THEME: IConsoleTheme,
        DEPENDENCY_LOGGER: ILogger,
    })

    _OPTION_TO_TYPE: ClassVar[MappingProxyType[str, type]] = MappingProxyType({
        OPTION_CHECKER: CheckerBundleOptions,
        OPTION_THEME: Mapping[str, str],
        OPTION_LOGGER: LoggerBundleOptions,
    })

    @classmethod
    def get_dependency_to_type(cls) -> MappingProxyType[str, type]:
        '''
            Returns the mapping of the reporter bundle dependencies to their types.

            :return: The mapping of the reporter bundle dependencies to their types.
            :exceptions: None.
        '''
        return cls._DEPENDENCY_TO_TYPE

    @classmethod
    def get_option_to_type(cls) -> MappingProxyType[str, type]:
        '''
            Returns the mapping of the reporter bundle options to their types.

            :return: The mapping of the reporter bundle options to their types.
            :exceptions: None.
        '''
        return cls._OPTION_TO_TYPE
