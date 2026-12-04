# -*- coding: UTF-8 -*-

'''
Module
    template_values.py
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
    Defines TemplateValuesPreparer for validating and computing template
    project name case variations.
'''

from __future__ import annotations

from collections.abc import Mapping

from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_empty, not_none

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class TemplateValuesPreparer:
    '''
        Defines TemplateValuesPreparer for computing template project name variants.

        It defines:

            :methods:
                | prepare - Validates and computes project name case variations.
                | get_version - Returns the module version.
    '''

    @classmethod
    def prepare(cls, template_values: Mapping[str, str]) -> dict[str, str]:
        '''
            Validates and computes name case variations from template values.

            :param template_values: The input replacement values.
            :return: The updated template values dictionary.
            :exceptions:
                | ATSValueError: The template values or project_name is missing/empty.
                | ATSTypeError:  The template values must be a Mapping.
        '''
        ctx: str = 'template_values_preparer::prepare(...)'
        not_none(template_values, ctx, 'the template values must be provided')
        istype(template_values, Mapping, ctx, 'the template values must be a mapping')
        project_name: str | None = template_values.get('project_name')
        not_empty(project_name, ctx, 'the template values must contain a non-empty project_name')

        values: dict[str, str] = dict(template_values)

        if 'project_name_dashed' not in values:
            values['project_name_dashed'] = project_name.replace('_', '-')

        if 'project_name_camel' not in values:
            values['project_name_camel'] = ''.join(
                word.capitalize() for word in project_name.replace('-', '_').split('_')
            )

        if 'project_name_upper' not in values:
            values['project_name_upper'] = project_name.upper().replace('-', '_')

        return values

    @classmethod
    def get_version(cls) -> str:
        '''
            Returns the module version.

            :return: The module version string.
            :exceptions: None.
        '''
        return __version__
