# -*- coding: UTF-8 -*-

'''
Module
    opt_validator.py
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
    Validator for the info bundle options.
'''

from __future__ import annotations

from collections.abc import Mapping, Sequence

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.setup.keys import InfoBundleKeys
from ats_utilities.info.setup.options import InfoBundleOptions
from ats_utilities.info.setup.schema import InfoSchema
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none, not_satisfied

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleOptionsValidator:
    '''
        Validator for the info bundle options.

        It defines:

            :methods:
                | validate - Validates the info bundle options.
                | is_valid - Checks if the info bundle options is valid.
    '''

    @classmethod
    def validate(cls, options: InfoBundleOptions) -> None:
        '''
            Validates the info bundle options.

            :param options: The info bundle options instance to be validated.
            :exceptions:
                | ATSValueError: The info bundle options must be provided and have proper values.
                | ATSTypeError:  The info bundle options must be an instance of Mapping and its
                |                attributes must be instances of their respective types.
        '''
        ctx: str = 'info_bundle_options_validator::validate(...)'
        not_none(options, ctx, 'the info bundle options must be provided')
        istype(options, Mapping, ctx, 'the info bundle options must be an instance of Mapping')

        for attr_name, expected_type in InfoBundleKeys.get_option_to_type().items():
            not_satisfied(attr_name not in options, ctx, f'the {attr_name} must be provided')
            attribute = options.get(attr_name)
            not_none(attribute, ctx, f'the {attr_name} must be provided and have proper attribute')
            istype(attribute, expected_type, ctx, f'the {attr_name} must be an instance of {expected_type.__name__}')

        info_structure: Mapping[str, object] = options[InfoBundleKeys.OPTION_INFO]
        required_config_keys: Sequence[str] = InfoSchema.get_required_config_keys()
        not_satisfied(
            not all(key in info_structure for key in required_config_keys),
            ctx,
            'the info structure must contain all required keys'
        )
        valid_keys: Sequence[str] = InfoSchema.get_config_keys()
        for key, value in info_structure.items():
            not_satisfied(key not in valid_keys, ctx, f'{key} is not a valid info configuration key')
            not_satisfied(
                not InfoSchema.is_optional_config_key(key) and value is None,
                ctx,
                'the info attribute for the required key must be provided'
            )

    @classmethod
    def is_valid(cls, options: InfoBundleOptions) -> bool:
        '''
            Checks if the info bundle options is valid.

            :param options: The info bundle options to be checked.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(options)
            return True
        except (ATSValueError, ATSTypeError):
            return False
