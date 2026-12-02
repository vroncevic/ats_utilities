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
    Defines the Base class with attribute(s) and method(s).
    Provides an API for base engine (application, tool, script).
'''

from __future__ import annotations

from ats_utilities.base.setup.bundle import BaseBundle
from ats_utilities.base.setup.validator import BaseBundleValidator
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.utils.reflection import to_str
from ats_utilities.validation.check_type import istype

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class Base:
    '''
        Defines the Base class with attribute(s) and method(s).
        Provides an API for base engine (application, tool, script).

        It defines:

            :attributes:
                | _is_initialized - Indicates if the base is initialized.
                | _bundle - The immutable BaseBundle containing core managers and context.
            :methods:
                | __init__ - Initializes base engine.
                | get_bundle - Gets the current configuration bundle.
                | update_bundle - Updates the configuration bundle.
                | is_initialized - Checks if the base engine is initialized.
                | process - Processes and runs application/tool/script.
                | __str__ - Returns the base engine as a string representation.
    '''

    _is_initialized: bool
    _bundle: BaseBundle

    def __init__(self, own: BaseBundle) -> None:
        '''
            Initializes base engine.

            :param own: The base bundle containing core components for base package.
            :exceptions:
                | ATSValueError: The base bundle must be provided and have proper values.
                | ATSTypeError:  The base bundle must be an instance of BaseBundle
                |                and its attributes must be instances of their
                |                respective interfaces and types.
        '''
        self._is_initialized = False
        BaseBundleValidator.validate(own)
        self._bundle = own
        components: tuple[object, ...] = (
            own.info_manager, own.splash_manager, own.option_manager
        )
        self._is_initialized = all(
            component is not None and component.is_initialized() for component in components
        )

    def get_bundle(self) -> BaseBundle:
        '''
            Gets the current base configuration bundle.

            :return: The base configuration bundle.
            :exceptions: None.
        '''
        return self._bundle

    def update_bundle(self, bundle: BaseBundle) -> bool:
        '''
            Updates the base configuration bundle.

            :param bundle: The base configuration bundle.
            :return: True if the configuration was successfully updated, False otherwise.
            :exceptions: None.
        '''
        try:
            BaseBundleValidator.validate(bundle)
            self._bundle = bundle
            components: tuple[object, ...] = (
                bundle.info_manager, bundle.splash_manager, bundle.option_manager
            )
            self._is_initialized = all(
                component is not None and component.is_initialized() for component in components
            )

            return self._is_initialized

        except (ATSValueError, ATSTypeError):
            return False

    def is_initialized(self) -> bool:
        '''
            Checks if the base engine is initialized.

            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        return self._is_initialized

    def process(self, verbose: bool = False) -> bool:
        '''
            Processes and runs the App/Tool/Script.

            :param verbose: The Enable/Disable the verbose option (default: False).
            :return: True if successful, otherwise False.
            :exceptions:
                | ATSTypeError:        The verbose parameter must be an instance of bool.
                | NotImplementedError: The base process method must be implemented by the derived class.
        '''
        ctx: str = 'base::process()'
        msg_verbose_istype: str = 'the verbose parameter must be an instance of bool'
        msg_not_implemented: str = f'{ctx} must be implemented by derived class'

        istype(verbose, bool, ctx, msg_verbose_istype)

        raise NotImplementedError(msg_not_implemented)

    def __str__(self) -> str:
        '''
            Returns the base engine as a string representation.

            :return: The Base engine as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
