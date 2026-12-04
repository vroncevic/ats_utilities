# -*- coding: UTF-8 -*-

'''
Module
    engine.py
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
    Defines the class ContextProvider with attribute(s) and method(s).
    Provides an API for getting the context information for method(s) and function(s).
'''

from __future__ import annotations

from inspect import currentframe
from types import FrameType
from typing import Final

from ats_utilities.utils.reflection import to_str
from ats_utilities.validation.check_value import not_none
from ats_utilities.validation.check_type import istype

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class ContextProvider:
    '''
        Defines the class ContextProvider with attribute(s) and method(s).
        Provides an API for getting the context information for method(s) and function(s).

        It defines:

            :attributes:
                | DEFAULT_STACK_INDEX_CALLER - The default index in the call stack to identify the caller.
                | _stack_index_caller - The index in the call stack to identify the caller.
            :methods:
                | __init__ - Initializes the context provider.
                | set_stack_index_caller - Sets the index in the call stack to identify the caller.
                | get_stack_index_caller - Returns the index in the call stack to identify the caller.
                | get_context - Returns the calling context.
                | __str__ - Returns the context provider as a string representation.
    '''

    DEFAULT_STACK_INDEX_CALLER: Final[int] = 2
    _stack_index_caller: int

    def __init__(self, stack_index_caller: int) -> None:
        '''
            Initializes the context provider.

            :param stack_index_caller: The index in the call stack to identify the caller.
            :exceptions:
                | ATSValueError: The stack index caller must be provided.
                | ATSTypeError:  The stack index caller must be an integer.
        '''
        ctx: str = 'context_provider::init(...)'
        not_none(stack_index_caller, ctx, 'the stack index caller must be provided')
        istype(stack_index_caller, int, ctx, 'the stack index caller must be an integer')
        self._stack_index_caller = stack_index_caller

    def set_stack_index_caller(self, stack_index_caller: int) -> None:
        '''
            Sets the index in the call stack to identify the caller.

            :param stack_index_caller: The index in the call stack to identify the caller.
            :exceptions:
                | ATSValueError: The stack index caller must be provided.
                | ATSTypeError:  The stack index caller must be an integer.
        '''
        ctx: str = 'context_provider::set_stack_index_caller(...)'
        msg_stack_index_caller_none: str = 'the stack index caller must be provided'
        msg_stack_index_caller_istype: str = 'the stack index caller must be an integer'

        not_none(stack_index_caller, ctx, msg_stack_index_caller_none)
        istype(stack_index_caller, int, ctx, msg_stack_index_caller_istype)

        self._stack_index_caller = stack_index_caller

    def get_stack_index_caller(self) -> int:
        '''
            Returns the index in the call stack to identify the caller.

            :return: The index in the call stack to identify the caller.
            :exceptions: None.
        '''
        return self._stack_index_caller

    def get_context(self) -> str:
        '''
            Returns the calling context.

            :return: The calling context information.
            :exceptions: None.
        '''
        frame: FrameType | None = currentframe()

        if frame is None:
            return '\nmod: <unknown>\n  def: <unknown>()'

        try:
            for _ in range(self._stack_index_caller):
                if frame.f_back is None:
                    break
                frame = frame.f_back

            filename: str = frame.f_code.co_filename
            func_name: str = frame.f_code.co_name

            if func_name == 'wrapper' and 'func' in frame.f_locals:
                func_obj: object = frame.f_locals['func']

                if hasattr(func_obj, '__name__'):
                    func_name = func_obj.__name__

            return f'\nmod: {filename}\n  def: {func_name}()'
        finally:
            frame = None

    def __str__(self) -> str:
        '''
            Returns the context provider as a string representation.

            :return: The context provider as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
