# -*- coding: UTF-8 -*-

'''
Module
    github_infrastructure.py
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
    Defines the GitHubInfrastructure class with attribute(s) and method(s).
    Provides an API for processing hyperlinks for splash screen.
'''

from __future__ import annotations

from collections.abc import Mapping
from types import MappingProxyType

from ats_utilities.context.bundle import ContextBundle
from ats_utilities.context.validator import ContextBundleValidator
from ats_utilities.splash.property.splash_property import SplashProperty
from ats_utilities.utils.reflection import to_str
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none
from ats_utilities.reporter.proxy_reporter import vreport
from ats_utilities.utils.dicts import require_keys, cherry_pick_dict

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class GitHubInfrastructure:
    '''
        Defines the GitHubInfrastructure class with attribute(s) and method(s).
        Provides an API for processing hyperlinks for splash screen.
        Note: Splash screen infrastructure comes from info configuration file as read only data.

        It defines:

            :attributes:
                | _REQUESTED_KEYS - The requested keys from infrastructure property.
                | _infrastructure_property - The GitHub infrastructure settings.
                | _context - The context bundle.
            :methods:
                | __init__ - Initializes the git hub infrastructure.
                | infrastructure_property - Property method for getting GitHub infrastructure.
                | get_info_text - Pre-processes info text.
                | get_issue_text - Pre-processes issue text.
                | get_author_text - Pre-processes author text.
                | __str__ - Returns the git hub infrastructure as a string representation.
    '''

    _REQUESTED_KEYS: frozenset[str] = frozenset([
        SplashProperty.ORGANIZATION_SETTING,
        SplashProperty.REPOSITORY_SETTING
    ])
    _infrastructure_property: Mapping[str, object]
    _context: ContextBundle

    def __init__(self, context_bundle: ContextBundle, settings: Mapping[str, object]) -> None:
        '''
            Initializes the git hub infrastructure.

            :param context_bundle: The context bundle for git hub infrastructure.
            :param settings: The project infrastructure property in Mapping format (read only data).
            :exceptions:
                | ATSValueError: The context bundle or settings are missing required values/keys.
                | ATSTypeError:  The context bundle or settings have invalid types.
        '''
        ContextBundleValidator.validate(context_bundle)
        ctx: str = 'github_infrastructure::__init__(...)'
        not_none(settings, ctx, 'the infrastructure property settings must be provided')
        istype(settings, Mapping, ctx, 'the infrastructure property settings must be a Mapping')
        require_keys(
            settings,
            GitHubInfrastructure._REQUESTED_KEYS,
            ctx,
            'the infrastructure property settings is missing required keys'
        )
        self._context = context_bundle
        self._infrastructure_property = MappingProxyType(
            cherry_pick_dict(settings, GitHubInfrastructure._REQUESTED_KEYS)
        )

    @property
    @vreport('getting infrastructure property {infrastructure_property}')
    def infrastructure_property(self) -> Mapping[str, object]:
        '''
            Property method for getting the infrastructure property.
            Note: Splash screen infrastructure comes from info configuration file as read only data.

            :return: The formatted infrastructure property in Mapping format (read only data).
            :exceptions:
                | ATSRuntimeError:   The decorator cannot be used on a standalone function.
                | ATSAttributeError: The class is required to provide a '_reporter' object to
                |                    use the @vreport decorator.
        '''
        return self._infrastructure_property

    @vreport('getting info text {infrastructure_property}')
    def get_info_text(self) -> str | None:
        '''
            Pre-processes info text for splash.
            Note: Splash screen infrastructure comes from info configuration file as read only data.

            :return: Hyperlink with info text | None.
            :exceptions:
                | ATSRuntimeError:   The decorator cannot be used on a standalone function.
                | ATSAttributeError: The class is required to provide a '_reporter' object to
                |                    use the @vreport decorator.
        '''
        org: object = self._infrastructure_property.get(SplashProperty.ORGANIZATION_SETTING)

        if org is None:
            return None

        repo: object = self._infrastructure_property.get(SplashProperty.REPOSITORY_SETTING)

        if repo is None:
            return None

        url_short: str = f'github.io/{repo}'
        url_long: str = f'https://{org}.github.io/{repo}'

        return f'\x1b]8;;{url_long}\a{url_short}\x1b]8;;\a'

    @vreport('getting issue text {infrastructure_property}')
    def get_issue_text(self) -> str | None:
        '''
            Pre-processes issue text for splash.
            Note: Splash screen infrastructure comes from info configuration file as read only data.

            :return: Hyperlink with issue info | None.
            :exceptions:
                | ATSRuntimeError:   The decorator cannot be used on a standalone function.
                | ATSAttributeError: The class is required to provide a '_reporter' object to
                |                    use the @vreport decorator.
        '''
        org: object = self._infrastructure_property.get(SplashProperty.ORGANIZATION_SETTING)

        if org is None:
            return None

        repo: object = self._infrastructure_property.get(SplashProperty.REPOSITORY_SETTING)

        if repo is None:
            return None

        url: str = f'https://github.com/{org}/{repo}/issues/new/choose'

        return f'\x1b]8;;{url}\agithub.io/issue\x1b]8;;\a'

    @vreport('getting author text {infrastructure_property}')
    def get_author_text(self) -> str | None:
        '''
            Pre-processes author text for splash.
            Note: Splash screen infrastructure comes from info configuration file as read only data.

            :return: Hyperlink with author info | None.
            :exceptions:
                | ATSRuntimeError:   The decorator cannot be used on a standalone function.
                | ATSAttributeError: The class is required to provide a '_reporter' object to
                |                    use the @vreport decorator.
        '''
        org: object = self._infrastructure_property.get(SplashProperty.ORGANIZATION_SETTING)

        if org is None:
            return None

        org_short: str = f'{org}.github.io'
        org_long: str = f'https://{org}.github.io/bio/'

        return f'\x1b]8;;{org_long}\a{org_short}\x1b]8;;\a'

    def __str__(self) -> str:
        '''
            Returns the git hub infrastructure as a string representation.

            :return: The Git hub infrastructure as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
