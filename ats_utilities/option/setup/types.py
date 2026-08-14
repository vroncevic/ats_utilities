# -*- coding: UTF-8 -*-

'''
Module
    option_namespace.py
Copyright
    Copyright (C) 2017 - 2026 Vladimir Roncevic <elektron.ronca@gmail.com>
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
    Defines protocol OptionNamespace and type aliases.
    Creates namespace definitions and type aliases for options.
'''

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Protocol

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2026, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.7'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class OptionNamespace(Protocol):
    '''
        Defines protocol OptionNamespace with attribute(s) and method(s).
        Creates protocol representing a Namespace-like result from an option parser.

        Implementations only need to provide a `__dict__` mapping (e.g. argparse.Namespace,
        types.SimpleNamespace, or a custom object) so callers can access attributes
        and call `vars()` to obtain a dict.

        It defines:
            :attributes:
                | __dict__ - A dictionary mapping attribute names to their values.
            :methods:
                | to_dict - Returns the namespace attributes as a dictionary.
                | has_option - Checks if the option exists in the namespace.
    '''

    __dict__: dict[str, object]

    def to_dict(self) -> dict[str, object]:
        '''
            Returns the namespace attributes as a dictionary.

            :return: The namespace attributes as a dictionary.
        '''
        return dict(self.__dict__)

    def has_option(self, name: str) -> bool:
        '''
            Checks if the option exists in the namespace.

            :param name: The name of the option.
            :return: True if option exists, False otherwise.
        '''
        return name in self.__dict__


# Type alias for optional sequence of strings representing command-line arguments
type OptArgs = Iterable[str] | None


# Type alias for tuple containing an option namespace and a list of unknown arguments
type KnownArgs = tuple[OptionNamespace, list[str]]


# Type alias for tuple containing command name and parsed parameters mapping
type ParsedCommand = tuple[str, Mapping[str, object]]
