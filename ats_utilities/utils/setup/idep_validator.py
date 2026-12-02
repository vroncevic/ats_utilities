# -*- coding: UTF-8 -*-

'''
Module
    idep_validator.py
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
    Protocol interface for all dependencies validators.
    Encapsulates standard validation behavior across dependencies.
'''

from __future__ import annotations

from typing import Protocol, runtime_checkable

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


@runtime_checkable
class IDependenciesValidator[DependenciesType](Protocol):
    '''
        Protocol interface for all dependencies validators.
        Encapsulates standard validation behavior across dependencies.

        It defines:

            :methods:
                | validate - Validates the dependencies.
                | is_valid - Checks if the dependencies are valid.
    '''

    @classmethod
    def validate(cls, dependencies: DependenciesType) -> None:
        '''
            Validates the dependencies.

            :param dependencies: The dependencies to be validated.
        '''

    @classmethod
    def is_valid(cls, dependencies: DependenciesType) -> bool:
        '''
            Checks if the dependencies are valid.

            :param dependencies: The dependencies to be checked.
            :return: True if valid, False otherwise.
        '''
