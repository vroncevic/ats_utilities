# -*- coding: UTF-8 -*-

'''
Module
    data_validator.py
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
    Defines the InfoDataValidator class for validating InfoData instances.
'''

from __future__ import annotations

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.data import InfoData
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none, not_satisfied

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoDataValidator:
    '''
        Validator for InfoData instances.

        It defines:

            :methods:
                | validate - Validates an InfoData instance and its field types.
                | is_valid - Checks whether an InfoData instance is valid.
    '''

    @classmethod
    def validate(cls, data: InfoData) -> None:
        '''
            Validates an InfoData instance and its field types.

            :param data: The InfoData instance to validate.
            :exceptions:
                | ATSValueError: InfoData or required fields must be provided and non-empty.
                | ATSTypeError:  InfoData or one of its fields has an invalid type.
        '''
        ctx: str = 'info_data_validator::validate(...)'
        not_none(data, ctx, 'the info data must be provided')
        istype(data, InfoData, ctx, 'the info data must be an instance of InfoData')

        required_str_fields: tuple[tuple[str, object], ...] = (
            ('name', data.name),
            ('version', data.version),
            ('licence', data.licence),
            ('build_date', data.build_date)
        )
        for field_name, field_value in required_str_fields:
            not_none(field_value, ctx, f'the {field_name} field must be provided')
            istype(field_value, str, ctx, f'the {field_name} field must be a string')
            not_satisfied(not field_value, ctx, f'the {field_name} field must not be empty')

        optional_str_fields: tuple[tuple[str, object], ...] = (
            ('repository', data.repository),
            ('organization', data.organization),
            ('logo', data.logo),
            ('log_file', data.log_file)
        )
        for field_name, field_value in optional_str_fields:
            if field_value is not None:
                istype(field_value, str, ctx, f'the {field_name} field must be a string')

        istype(data.use_github, bool, ctx, 'the use_github field must be a bool')
        istype(data.info_ok, bool, ctx, 'the info_ok field must be a bool')

    @classmethod
    def is_valid(cls, data: InfoData) -> bool:
        '''
            Checks whether an InfoData instance is valid.

            :param data: The InfoData instance to check.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(data)
            return True
        except (ATSValueError, ATSTypeError):
            return False
