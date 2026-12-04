# -*- coding: UTF-8 -*-

'''
Module
    dep_validator.py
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
    Validator for the info bundle dependencies.
'''

from __future__ import annotations

from collections.abc import Mapping

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.setup.dependencies import InfoBundleDependencies
from ats_utilities.info.setup.keys import InfoBundleKeys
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


class InfoBundleDependenciesValidator:
    '''
        Validator for the info bundle dependencies.

        It defines:

            :methods:
                | validate - Validates the info bundle dependencies.
                | is_valid - Checks if the info bundle dependencies are valid.
    '''

    @classmethod
    def validate(cls, dependencies: InfoBundleDependencies) -> None:
        '''
            Validates the info bundle dependencies.

            :param dependencies: The info bundle dependencies mapping to validate.
            :exceptions:
                | ATSValueError: Dependencies must be provided and contain required keys.
                | ATSTypeError:  Dependencies must be a Mapping with properly typed values.
        '''
        ctx: str = 'info_bundle_dependencies_validator::validate(...)'
        not_none(dependencies, ctx, 'the info bundle dependencies must be provided')
        istype(dependencies, Mapping, ctx, 'the info bundle dependencies must be an instance of Mapping')

        for attr_name, expected_type in InfoBundleKeys.get_dependency_to_type().items():
            not_satisfied(attr_name not in dependencies, ctx, f'the {attr_name} must be provided')
            attribute = dependencies.get(attr_name)
            not_none(attribute, ctx, f'the {attr_name} must be provided and have proper value')
            istype(attribute, expected_type, ctx, f'the {attr_name} must be an instance of {expected_type.__name__}')

    @classmethod
    def is_valid(cls, dependencies: InfoBundleDependencies) -> bool:
        '''
            Checks if the info bundle dependencies are valid.

            :param dependencies: The info bundle dependencies to check.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(dependencies)
            return True
        except (ATSValueError, ATSTypeError):
            return False
