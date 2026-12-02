# -*- coding: UTF-8 -*-

'''
Module
    member_data_validator.py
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
    Validator for TarMemberData instances.
'''

from __future__ import annotations

from collections.abc import Mapping
from tarfile import TarFile, TarInfo

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.generation.tar.member_data import TarMemberData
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


class TarMemberDataValidator:
    '''
        Validator for the tar member data.

        It defines:

            :methods:
                | validate - Validates the tar member data.
                | is_valid - Checks if the tar member data is valid.
    '''

    @classmethod
    def validate(cls, data: TarMemberData) -> None:
        '''
            Validates the tar member data.

            :param data: The tar member data to be validated.
            :exceptions:
                | ATSValueError: The tar member data must be provided and have proper values.
                | ATSTypeError:  The tar member data must be an instance of TarMemberData and
                |                its attributes must be instances of their respective types.
        '''
        ctx: str = 'tar_member_data_validator::validate(...)'
        not_none(data, ctx, 'the data must be provided')
        istype(data, TarMemberData, ctx, 'the data must be an instance of TarMemberData')

        not_none(data.tar, ctx, 'the tar must be provided')
        not_none(data.member, ctx, 'the member must be provided')
        not_none(data.dest_full_path, ctx, 'the destination full path must be provided')
        not_none(data.vals, ctx, 'the values must be provided')

        istype(data.tar, TarFile, ctx, 'the tar must be a TarFile instance')
        istype(data.member, TarInfo, ctx, 'the member must be a TarInfo instance')
        istype(data.dest_full_path, str, ctx, 'the destination full path must be a string')
        istype(data.vals, Mapping, ctx, 'the values must be a mapping')

    @classmethod
    def is_valid(cls, data: TarMemberData) -> bool:
        '''
            Checks if the tar member data is valid.

            :param data: The tar member data to be checked.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(data)
            return True

        except (ATSValueError, ATSTypeError):
            return False
