# -*- coding: UTF-8 -*-

'''
Module
    iopt_validator.py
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
    Protocol interface for all options validators.
    Encapsulates standard validation behavior across options.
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
class IOptionsValidator[OptionsType](Protocol):
    '''
        Protocol interface for all options validators.
        Encapsulates standard validation behavior across options.

        It defines:

            :methods:
                | validate - Validates the options.
                | is_valid - Checks if the options are valid.
    '''

    @classmethod
    def validate(cls, options: OptionsType) -> None:
        '''
            Validates the options.

            :param options: The options to be validated.
        '''

    @classmethod
    def is_valid(cls, options: OptionsType) -> bool:
        '''
            Checks if the options are valid.

            :param options: The options to be checked.
            :return: True if valid, False otherwise.
        '''
