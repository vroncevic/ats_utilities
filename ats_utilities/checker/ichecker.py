# -*- coding: UTF-8 -*-

'''
Module
    ichecker.py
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
    Defines the abstract class IChecker with method(s).
    Provides an interface for checking parameters used by method(s) or function(s).
'''

from __future__ import annotations

from typing import Protocol, runtime_checkable

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


@runtime_checkable
class IChecker[ConfigType, ParametersSpecification, ValidationResult](Protocol):
    '''
        Defines the abstract class IChecker with method(s).
        Provides an interface for checking parameters used by method(s) or function(s).

        It defines:

            :methods:
                | get_bundle - Gets the current checker configuration bundle.
                | update_bundle - Updates the checker configuration bundle.
                | validates_parameters - Validates the parameters that are used by method(s) or function(s).
                | is_initialized - Checks if the checker is initialized.
                | __str__ - Returns the checker as a string representation.
    '''

    def get_bundle(self) -> ConfigType:
        '''
            Gets the current checker configuration bundle.

            :return: The checker configuration bundle.
        '''


    def update_bundle(self, bundle: ConfigType) -> bool:
        '''
            Updates the checker configuration bundle.

            :param bundle: The checker configuration bundle.
        '''


    def validates_parameters(self, parameters: ParametersSpecification) -> ValidationResult:
        '''
            Validates the parameters that are used by method(s) or function(s).

            :param parameters: The specification of the parameters that are to be validated.
            :return: The result of the validation.
        '''


    def is_initialized(self) -> bool:
        '''
            Checks if the checker is initialized.

            :return: True if successful, otherwise False.
        '''


    def __str__(self) -> str:
        '''
            Returns the checker as a string representation.

            :return: The checker as a string representation.
        '''
