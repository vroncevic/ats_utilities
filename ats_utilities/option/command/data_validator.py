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
    Validator for the option data.
'''

from __future__ import annotations

from collections.abc import Sequence

from ats_utilities.option.command.data import OptionData
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class OptionDataValidator:
    '''
        Validator for the option data.

        It defines:

            :methods:
                | validate - Validates the option data.
    '''

    @classmethod
    def validate(cls, data: OptionData) -> None:
        '''
            Validates the option data.

            :param data: The option data instance to be validated.
            :exceptions:
                | ATSValueError: The option data must be provided and have proper values.
                | ATSTypeError:  The option data must be an instance of OptionData and its
                |                attributes must be instances of their respective types.
        '''
        ctx: str = 'option_data_validator::validate(...)'
        msg_data_none: str = 'the data must be provided'
        msg_data_istype: str = 'the data must be an instance of OptionData'
        msg_name_none: str = 'the name must be provided'
        msg_name_istype: str = 'the name must be a string'
        msg_help_text_none: str = 'the help text must be provided'
        msg_help_text_istype: str = 'the help text must be a string'
        msg_action_istype: str = 'the action must be a string'
        msg_required_istype: str = 'the required must be a boolean'
        msg_choices_istype: str = 'the choices must be a sequence'
        msg_nargs_istype: str = 'the nargs must be a string or an integer'

        not_none(data, ctx, msg_data_none)
        istype(data, OptionData, ctx, msg_data_istype)

        not_none(data.name, ctx, msg_name_none)
        istype(data.name, str, ctx, msg_name_istype)

        not_none(data.help_text, ctx, msg_help_text_none)
        istype(data.help_text, str, ctx, msg_help_text_istype)

        if data.action is not None:
            istype(data.action, str, ctx, msg_action_istype)

        if data.required is not None:
            istype(data.required, bool, ctx, msg_required_istype)

        if data.choices is not None:
            istype(data.choices, Sequence, ctx, msg_choices_istype)

        if data.nargs is not None:
            istype(data.nargs, (str, int), ctx, msg_nargs_istype)

    @classmethod
    def is_valid(cls, data: OptionData) -> bool:
        '''
            Checks if the data is valid.

            :param data: The data to be checked.
            :return: True if valid, False otherwise.
        '''
        try:
            cls.validate(data)
            return True
        except (ATSValueError, ATSTypeError):
            return False
