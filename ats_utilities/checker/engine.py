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
    Defines the Checker class with attribute(s) and method(s).
    Concrete implementation of the parameter(s) checker.
    Mechanism for checking the parameters that are used by method(s) or function(s).
'''

from __future__ import annotations

from ats_utilities.checker.setup.types import (
    Parameters, ParametersMeta, Result, CheckerErrorType
)
from ats_utilities.checker.setup.bundle import CheckerBundle
from ats_utilities.checker.setup.validator import CheckerBundleValidator
from ats_utilities.checker.reporter.data import CheckReporterData
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class Checker:
    '''
        Defines the Checker class with attribute(s) and method(s).
        Concrete implementation of the parameter(s) checker.
        Mechanism for checking the parameters that are used by method(s) or function(s).

        It defines:

            :attributes:
                | _is_initialized - Indicates if the checker component is initialized.
                | _bundle - The immutable CheckerBundle containing checker collaborators.
            :methods:
                | __init__ - Initializes the checker.
                | get_bundle - Gets the current checker configuration bundle.
                | update_bundle - Updates the checker configuration bundle.
                | validates_parameters - Validates the parameters that are used by method(s) or function(s).
                | is_initialized - Checks if the checker is initialized.
                | __str__ - Returns the checker as a string representation.
    '''

    _is_initialized: bool
    _bundle: CheckerBundle

    def __init__(self, own: CheckerBundle) -> None:
        '''
            Initializes the checker.

            :param own: The checker bundle that is used to initialize the checker.
            :exceptions:
                | ATSValueError: The checker bundle must be provided and have proper values.
                | ATSTypeError:  The checker bundle must be an instance of CheckerBundle
                |                and its attributes must be instances of their
                |                respective interfaces and types.
        '''
        self._is_initialized = False
        CheckerBundleValidator.validate(own)
        self._bundle = own
        self._is_initialized = True

    def get_bundle(self) -> CheckerBundle:
        '''
            Gets the current checker configuration bundle.

            :return: The checker configuration bundle.
            :exceptions: None.
        '''
        return self._bundle

    def update_bundle(self, bundle: CheckerBundle) -> bool:
        '''
            Updates the checker configuration bundle.

            :param bundle: The checker configuration bundle.
            :return: True if the configuration was successfully updated, False otherwise.
            :exceptions: None.
        '''
        try:
            CheckerBundleValidator.validate(bundle)
            self._bundle = bundle
            self._is_initialized = True

            return True

        except (ATSValueError, ATSTypeError):
            return False

    def validates_parameters(self, parameters: Parameters) -> Result:
        '''
            Validates the parameters that are used by method(s) or function(s).

            :param parameters: The specification of the parameters that are to be validated.
            :return: The result of the validation (message report and error id).
            :exceptions: None.
        '''
        context: str = self._bundle.context_provider.get_context()
        parameters_meta: list[ParametersMeta] = []
        err_indices: list[int] = []
        error_id: int = CheckerErrorType.NO_ERROR

        if parameters is None:
            msg: str = f'{context} format wrong during checking parameters'

            try:
                msg = self._bundle.check_reporter.build_message(
                    CheckReporterData(
                        context=context,
                        parameters_meta=(),
                        err_indices=(),
                        is_fmt_err=True
                    )
                )

            except (ATSValueError, ATSTypeError) as exc:
                msg = f'{context} format wrong during checking parameters ({exc})'

            return msg, CheckerErrorType.FORMAT_ERROR

        is_fmt_err: bool = False

        for index, (exp_type, inst) in enumerate(parameters):

            try:
                if not self._bundle.format_validator.is_valid(exp_type):
                    is_fmt_err = True
                    error_id = CheckerErrorType.FORMAT_ERROR
                    break

                ptype, pname = self._bundle.format_validator.split(exp_type)
                parameters_meta.append((pname, ptype, inst))

            except (ATSValueError, ATSTypeError):
                is_fmt_err = True
                error_id = CheckerErrorType.FORMAT_ERROR
                break

            try:
                if not self._bundle.type_validator.is_match(inst, ptype):
                    err_indices.append(index)
                    error_id = error_id or CheckerErrorType.TYPE_ERROR

            except (ATSValueError, ATSTypeError):
                err_indices.append(index)
                error_id = error_id or CheckerErrorType.TYPE_ERROR

        report_msg: str = f'{context} error during building check report'

        try:
            report_msg = self._bundle.check_reporter.build_message(
                CheckReporterData(
                    context=context,
                    parameters_meta=parameters_meta,
                    err_indices=err_indices,
                    is_fmt_err=is_fmt_err
                )
            )
        except (ATSValueError, ATSTypeError) as exc:
            report_msg = f'{context} error during building check report ({exc})'

        return report_msg, error_id

    def is_initialized(self) -> bool:
        '''
            Checks if the checker is initialized.

            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        return self._is_initialized

    def __str__(self) -> str:
        '''
            Returns the checker as a string representation.

            :return: The checker as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
