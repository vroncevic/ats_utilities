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
    Defines the Reporter class with attribute(s) and method(s).
    Implements an API for the reporting of messages.
'''

from __future__ import annotations

from collections.abc import Mapping, Sequence
from logging import DEBUG, INFO, WARNING, ERROR
from types import MappingProxyType
from typing import ClassVar

from ats_utilities.reporter.setup.bundle import ReporterBundle
from ats_utilities.reporter.setup.validator import ReporterBundleValidator
from ats_utilities.reporter.theme.types import MessageKey
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class Reporter:
    '''
        Defines the Reporter class with attribute(s) and method(s).
        Implements an API for the reporting of messages.

        It defines:

            :attributes:
                | LEVEL_MAP - Mapping of MessageKey severities to logging levels.
                | _bundle - The immutable ReporterBundle containing checker, theme, and logger.
                | _is_initialized - Indicates whether the reporter is initialized.
            :methods:
                | __init__ - Initializes the reporter.
                | get_bundle - Gets the current reporter configuration bundle.
                | update_bundle - Updates the reporter configuration bundle.
                | report - Formats and logs a message for the given MessageKey.
                | is_initialized - Checks if the reporter is initialized.
                | __str__ - Returns the reporter as a string representation.
    '''

    LEVEL_MAP: ClassVar[Mapping[MessageKey, int]] = MappingProxyType({
        MessageKey.VERBOSE: DEBUG,
        MessageKey.SUCCESS: INFO,
        MessageKey.WARNING: WARNING,
        MessageKey.ERROR: ERROR
    })
    _bundle: ReporterBundle
    _is_initialized: bool

    def __init__(self, own: ReporterBundle) -> None:
        '''
            Initializes the reporter.

            :param own: The reporter bundle.
            :exceptions:
                | ATSValueError: Reporter bundle must be provided and have proper values.
                | ATSTypeError:  Reporter bundle must be an instance of ReporterBundle
                |                and its attributes must be instances of their
                |                respective types.
        '''
        self._is_initialized = False
        ReporterBundleValidator.validate(own)
        self._bundle = own
        self._is_initialized = True

    def get_bundle(self) -> ReporterBundle:
        '''
            Gets the current reporter configuration bundle.

            :return: The ReporterBundle containing the current reporter setup.
            :exceptions: None.
        '''
        return self._bundle

    def update_bundle(self, bundle: ReporterBundle) -> bool:
        '''
            Updates the reporter configuration using a reporter bundle.

            :param bundle: The reporter bundle with reporter and reporting parameters.
            :return: True if the configuration was successfully updated, otherwise False.
            :exceptions: None.
        '''
        try:
            ReporterBundleValidator.validate(bundle)
            self._bundle = bundle
            self._is_initialized = True

            return True

        except (ATSValueError, ATSTypeError):
            return False

    def report(self, key: MessageKey, message: Sequence[object]) -> None:
        '''
            Formats and logs a message for the given MessageKey.

            :param key: The message severity key (VERBOSE, SUCCESS, WARNING, ERROR).
            :param message: The sequence with the message components.
            :exceptions:
                | ATSValueError: The key or message must be provided.
                | ATSTypeError:  The key must be a MessageKey and message a Sequence.
        '''
        ctx: str = 'reporter::report(...)'
        not_none(key, ctx, 'the message key must be provided')
        istype(key, MessageKey, ctx, 'the message key must be a MessageKey')
        not_none(message, ctx, 'the message must be provided')
        istype(message, Sequence, ctx, 'the message must be a Sequence')

        formatted: str = self._bundle.theme.format_message(message, key)
        if formatted:
            self._bundle.logger.write_log(self.LEVEL_MAP[key], formatted)

    def is_initialized(self) -> bool:
        '''
            Checks if the reporter is initialized.

            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        return self._is_initialized

    def __str__(self) -> str:
        '''
            Returns the reporter as a string representation.

            :return: The reporter as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
