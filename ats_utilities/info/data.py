# -*- coding: UTF-8 -*-

'''
Module
    data.py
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
    Defines the InfoData immutable value object for application metadata.
'''

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType

from ats_utilities.utils.reflection import instance_to_dict

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


@dataclass(slots=True, frozen=True, kw_only=True)
class InfoData:
    '''
        Immutable value object holding application/tool/script metadata.

        It defines:

            :attributes:
                | name - The required application/tool/script name.
                | version - The required application/tool/script version.
                | licence - The required application/tool/script licence.
                | build_date - The required application/tool/script build date.
                | repository - The optional application/tool/script repository.
                | organization - The optional application/tool/script organization.
                | use_github - Indicates whether GitHub infrastructure is used.
                | logo - The optional path to the application/tool/script logo.
                | log_file - The optional path to the application/tool/script log file.
                | info_ok - Indicates whether all required info fields are valid.
            :methods:
                | to_dict - Converts InfoData to a dictionary.
                | to_config_mapping - Converts InfoData to a read-only config key mapping.
    '''

    name: str
    version: str
    licence: str
    build_date: str
    repository: str | None
    organization: str | None
    use_github: bool
    logo: str | None
    log_file: str | None
    info_ok: bool

    def to_dict(self) -> dict[str, object]:
        '''
            Converts InfoData to a dictionary.

            :return: The dictionary representation of InfoData.
            :exceptions:
                | ATSValueError: Instance must be provided.
                | ATSValueError: Instance must be a dataclass.
        '''
        return instance_to_dict(self)

    def to_config_mapping(self) -> MappingProxyType[str, object]:
        '''
            Converts InfoData to an immutable mapping keyed by ATS config keys.

            :return: Read-only mapping of non-None ATS configuration entries.
            :exceptions: None.
        '''
        entries: dict[str, object] = {
            'ats_name': self.name,
            'ats_version': self.version,
            'ats_licence': self.licence,
            'ats_build_date': self.build_date,
            'ats_repository': self.repository,
            'ats_organization': self.organization,
            'ats_use_github_infrastructure': self.use_github,
            'ats_logo_path': self.logo,
            'ats_log_file': self.log_file,
            'ats_info_ok': self.info_ok
        }

        return MappingProxyType({key: val for key, val in entries.items() if val is not None})
