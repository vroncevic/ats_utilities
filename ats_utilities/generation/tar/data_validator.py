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
    Validator for TarData instances.
'''

from __future__ import annotations

from collections.abc import Mapping, Sequence

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.generation.tar.data import TarData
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


class TarDataValidator:
    '''
        Validator for the tar data.

        It defines:

            :methods:
                | validate - Validates the tar data.
                | is_valid - Checks if the tar data is valid.
    '''

    @classmethod
    def validate(cls, data: TarData) -> None:
        '''
            Validates the tar data.

            :param data: The tar data to be validated.
            :exceptions:
                | ATSValueError: The tar data must be provided and have proper values.
                | ATSTypeError:  The tar data must be an instance of TarData and
                |                its attributes must be instances of their respective types.
        '''
        ctx: str = 'tar_data_validator::validate(...)'
        not_none(data, ctx, 'the data must be provided')
        istype(data, TarData, ctx, 'the data must be an instance of TarData')

        not_none(data.archive_path, ctx, 'the archive path must be provided')
        not_none(data.target_dir, ctx, 'the target directory must be provided')
        not_none(data.source_dir, ctx, 'the source directory must be provided')
        not_none(data.path_replacements, ctx, 'the path replacements must be provided')
        not_none(data.exclude_patterns, ctx, 'the exclude patterns must be provided')
        not_none(data.vals, ctx, 'the values must be provided')

        istype(data.archive_path, str, ctx, 'the archive path must be a string')
        istype(data.target_dir, str, ctx, 'the target directory must be a string')
        istype(data.source_dir, str, ctx, 'the source directory must be a string')
        istype(data.path_replacements, Mapping, ctx, 'the path replacements must be a mapping')
        istype(data.exclude_patterns, Sequence, ctx, 'the exclude patterns must be a sequence')
        istype(data.vals, Mapping, ctx, 'the values must be a mapping')

    @classmethod
    def is_valid(cls, data: TarData) -> bool:
        '''
            Checks if the data is valid.

            :param data: The data to be checked.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(data)
            return True

        except (ATSValueError, ATSTypeError):
            return False
