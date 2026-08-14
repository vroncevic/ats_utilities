# -*- coding: UTF-8 -*-

'''
Module
    validator.py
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
    Validator for the info bundle.
'''

from __future__ import annotations

from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.info.name.iname import IName
from ats_utilities.info.version.iversion import IVersion
from ats_utilities.info.licence.ilicence import ILicence
from ats_utilities.info.build_date.ibuild_date import IBuildDate
from ats_utilities.info.repository.irepository import IRepository
from ats_utilities.info.organization.iorganization import IOrganization
from ats_utilities.info.use_github.iuse_github import IUseGitHub
from ats_utilities.info.logo.ilogo import ILogo
from ats_utilities.info.log_file.ilog_file import ILogFile
from ats_utilities.info.info_ok.iinfo_ok import IInfoOk
from ats_utilities.context.bundle import ContextBundle
from ats_utilities.context.validator import ContextBundleValidator
from ats_utilities.exceptions import ATSValueError, ATSTypeError
from ats_utilities.validation.check_value import not_empty, not_none
from ats_utilities.validation.check_type import istype

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2026, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.7'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleValidator:
    '''
        Validator for the info bundle.

        It defines:

            :methods:
                | validate - Validates the info bundle.
                | is_valid - Checks if the info bundle is valid.
    '''

    @classmethod
    def _validate_presence(cls, bundle: InfoBundle, ctx: str) -> None:
        '''Validates that all required fields are provided.'''
        not_none(bundle.name, ctx, 'the name must be provided')
        not_none(bundle.version, ctx, 'the version must be provided')
        not_none(bundle.licence, ctx, 'the licence must be provided')
        not_none(bundle.build_date, ctx, 'the build date must be provided')
        not_none(bundle.repository, ctx, 'the repository must be provided')
        not_none(bundle.organization, ctx, 'the organization must be provided')
        not_none(bundle.use_github, ctx, 'the use github must be provided')
        not_none(bundle.logo, ctx, 'the logo must be provided')
        not_none(bundle.log_file, ctx, 'the log file must be provided')
        not_none(bundle.info_ok, ctx, 'the info ok must be provided')
        not_none(bundle.context_bundle, ctx, 'the context bundle must be provided')

    @classmethod
    def _validate_types(cls, bundle: InfoBundle, ctx: str) -> None:
        '''Validates empty constraints and type matches.'''
        not_empty(bundle.name, ctx, 'the name must be not empty')
        not_empty(bundle.version, ctx, 'the version must be not empty')
        not_empty(bundle.licence, ctx, 'the licence must be not empty')
        not_empty(bundle.build_date, ctx, 'the build date must be not empty')

        istype(bundle.name, IName, ctx, 'the name must be an instance of IName')
        istype(bundle.version, IVersion, ctx, 'the version must be an instance of IVersion')
        istype(bundle.licence, ILicence, ctx, 'the licence must be an instance of ILicence')
        istype(bundle.build_date, IBuildDate, ctx, 'the build date must be an instance of IBuildDate')
        istype(bundle.repository, IRepository, ctx, 'the repository must be an instance of IRepository')
        istype(bundle.organization, IOrganization, ctx, 'the organization must be an instance of IOrganization')
        istype(bundle.use_github, IUseGitHub, ctx, 'the use github must be an instance of IUseGitHub')
        istype(bundle.logo, ILogo, ctx, 'the logo must be an instance of ILogo')
        istype(bundle.log_file, ILogFile, ctx, 'the log file must be an instance of ILogFile')
        istype(bundle.info_ok, IInfoOk, ctx, 'the info ok must be an instance of IInfoOk')
        istype(bundle.context_bundle, ContextBundle, ctx, 'the context bundle must be an instance of ContextBundle')

    @classmethod
    def validate(cls, bundle: InfoBundle) -> None:
        '''
            Validates the info bundle.

            :param bundle: The info bundle instance to be validated.
            :exceptions:
                | ATSValueError: The info bundle must be provided and have proper values.
                | ATSTypeError:  The info bundle must be an instance of InfoBundle and its
                |                attributes must be instances of their respective types.
        '''
        ctx: str = 'info_bundle_validator::validate(...)'

        not_none(bundle, ctx, 'the info bundle must be provided and have proper values')
        istype(bundle, InfoBundle, ctx, 'the info bundle must be an instance of InfoBundle')

        cls._validate_presence(bundle, ctx)
        cls._validate_types(bundle, ctx)

        ContextBundleValidator.validate(bundle.context_bundle)

    @classmethod
    def is_valid(cls, bundle: InfoBundle) -> bool:
        '''
            Checks if the info bundle is valid.

            :param bundle: The info bundle to be checked.
            :return: True if valid, False otherwise.
        '''
        try:
            cls.validate(bundle)
            return True
        except (ATSValueError, ATSTypeError):
            return False
