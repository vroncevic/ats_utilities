# -*- coding: UTF-8 -*-

'''
Module
    validator.py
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
    Validator for the info bundle.
'''

from __future__ import annotations

from ats_utilities.context.validator import ContextBundleValidator
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.data_validator import InfoDataValidator
from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleValidator:
    '''
        Validator for the info bundle.

        It defines:

            :methods:
                | validate - Validates the info bundle.
                | is_valid - Checks if the info bundle is valid.
    '''

    @classmethod
    def validate(cls, bundle: InfoBundle) -> None:
        '''
            Validates the info bundle.

            :param bundle: The info bundle instance to validate.
            :exceptions:
                | ATSValueError: The info bundle must be provided and have proper values.
                | ATSTypeError:  The info bundle must be an instance of InfoBundle with valid fields.
        '''
        ctx: str = 'info_bundle_validator::validate(...)'
        not_none(bundle, ctx, 'the info bundle must be provided')
        istype(bundle, InfoBundle, ctx, 'the info bundle must be an instance of InfoBundle')

        InfoDataValidator.validate(bundle.data)
        ContextBundleValidator.validate(bundle.context_bundle)

    @classmethod
    def is_valid(cls, bundle: InfoBundle) -> bool:
        '''
            Checks if the info bundle is valid.

            :param bundle: The info bundle to check.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(bundle)
            return True
        except (ATSValueError, ATSTypeError):
            return False
