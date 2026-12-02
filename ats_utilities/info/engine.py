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
    Defines the InfoManager class with attribute(s) and method(s).
    Provides a read-only API for application/tool/script metadata.
'''

from __future__ import annotations

from collections.abc import Mapping

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.info.setup.validator import InfoBundleValidator
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoManager:
    '''
        Defines the InfoManager class with attribute(s) and method(s).
        Provides a read-only API for application/tool/script metadata.

        It defines:

            :attributes:
                | _bundle - The immutable InfoBundle containing InfoData and ContextBundle.
                | _is_initialized - Indicates whether the info manager is initialized.
            :methods:
                | __init__ - Initializes the InfoManager.
                | get_bundle - Gets current info bundle.
                | update_bundle - Atomically validates and updates the info bundle.
                | get_info - Gets the read-only configuration mapping.
                | is_initialized - Checks if the info manager is initialized and valid.
                | __str__ - Returns the info manager as a string representation.
    '''

    _is_initialized: bool
    _bundle: InfoBundle

    def __init__(self, own: InfoBundle) -> None:
        '''
            Initializes the InfoManager.

            :param own: The bundle with InfoData and ContextBundle.
            :exceptions:
                | ATSValueError: Info bundle must be provided and have proper values.
                | ATSTypeError:  Info bundle must be an instance of InfoBundle with valid fields.
        '''
        self._is_initialized = False
        InfoBundleValidator.validate(own)
        self._bundle = own
        self._is_initialized = True

    def get_bundle(self) -> InfoBundle:
        '''
            Gets current info bundle.

            :return: The info bundle.
            :exceptions: None.
        '''
        return self._bundle

    def update_bundle(self, bundle: InfoBundle) -> bool:
        '''
            Atomically validates and updates the info configuration bundle.

            :param bundle: The new info bundle.
            :return: True if updated successfully, False otherwise (preserving previous state).
            :exceptions: None.
        '''
        try:
            InfoBundleValidator.validate(bundle)
            self._bundle = bundle
            self._is_initialized = True
            return True

        except (ATSValueError, ATSTypeError):
            return False

    def get_info(self) -> Mapping[str, object]:
        '''
            Gets the read-only configuration mapping.

            :return: Immutable mapping of non-None ATS configuration entries.
            :exceptions: None.
        '''
        return self._bundle.data.to_config_mapping()

    def is_initialized(self) -> bool:
        '''
            Checks if the info manager is initialized and metadata is valid.

            :return: True if initialized and info_ok is True, otherwise False.
            :exceptions: None.
        '''
        return self._is_initialized and self._bundle.data.info_ok

    def __str__(self) -> str:
        '''
            Returns the info manager as a string representation.

            :return: The InfoManager as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
