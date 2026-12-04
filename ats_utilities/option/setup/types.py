# -*- coding: UTF-8 -*-

'''
Module
    types.py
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
    Defines type aliases for option parsing.
'''

from __future__ import annotations

from argparse import Namespace
from collections.abc import Iterable, Mapping
from types import SimpleNamespace

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'

# Type alias for namespace-like result returned by option parsers
type OptionNamespace = Namespace | SimpleNamespace

# Type alias for optional sequence of strings representing command-line arguments
type OptArgs = Iterable[str] | None

# Type alias for tuple containing an option namespace and a list of unknown arguments
type KnownArgs = tuple[OptionNamespace, list[str]]

# Type alias for tuple containing command name and parsed parameters mapping
type ParsedCommand = tuple[str, Mapping[str, object]]
