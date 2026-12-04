# -*- coding: UTF-8 -*-

'''
Module
    factory.py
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
    A factory for creating an info bundle.
'''

from __future__ import annotations

from collections.abc import Mapping

from ats_utilities.context.bundle import ContextBundle
from ats_utilities.info.data import InfoData
from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.info.setup.dependencies import InfoBundleDependencies
from ats_utilities.info.setup.keys import InfoBundleKeys
from ats_utilities.info.setup.opt_validator import InfoBundleOptionsValidator
from ats_utilities.info.setup.options import InfoBundleOptions
from ats_utilities.info.setup.registry import InfoBundleRegistry
from ats_utilities.info.setup.schema import InfoSchema

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleFactory:
    '''
        A factory for creating an InfoBundle.

        It defines:

            :methods:
                | create_bundle - Creates an info bundle with pre-configured options.
                | get_version - Returns the factory version.
    '''

    @classmethod
    def create_bundle(cls, options: InfoBundleOptions) -> InfoBundle:
        '''
            Creates an info bundle with pre-configured options.

            :param options: The dictionary containing info options.
            :return: The info bundle.
            :exceptions:
                | ATSValueError: Options, dependencies, or bundle values are invalid.
                | ATSTypeError:  Options, dependencies, or bundle types are invalid.
        '''
        InfoBundleOptionsValidator.validate(options)

        info_cfg: Mapping[str, object] = options[InfoBundleKeys.OPTION_INFO]
        context_bundle: ContextBundle = options[InfoBundleKeys.OPTION_CONTEXT_BUNDLE]

        raw_use_github: object = info_cfg.get(InfoBundleKeys.ATS_USE_GITHUB_INFRASTRUCTURE, False)
        use_github: bool = raw_use_github == 'True' if isinstance(raw_use_github, str) else bool(raw_use_github)

        required_values: tuple[object, ...] = tuple(
            info_cfg.get(key) for key in InfoSchema.get_required_config_keys()
        )
        all_required_valid: bool = all(val is not None and val != '' for val in required_values)

        info_data: InfoData = InfoData(
            name=info_cfg.get(InfoBundleKeys.ATS_NAME),
            version=info_cfg.get(InfoBundleKeys.ATS_VERSION),
            licence=info_cfg.get(InfoBundleKeys.ATS_LICENCE),
            build_date=info_cfg.get(InfoBundleKeys.ATS_BUILD_DATE),
            repository=info_cfg.get(InfoBundleKeys.ATS_REPOSITORY),
            organization=info_cfg.get(InfoBundleKeys.ATS_ORGANIZATION),
            use_github=use_github,
            logo=info_cfg.get(InfoBundleKeys.ATS_LOGO_PATH),
            log_file=info_cfg.get(InfoBundleKeys.ATS_LOG_FILE),
            info_ok=all_required_valid
        )

        return InfoBundleRegistry.create_bundle(
            InfoBundleDependencies(data=info_data, context_bundle=context_bundle)
        )

    @classmethod
    def get_version(cls) -> str:
        '''
            Returns the factory version.

            :return: The factory version.
            :exceptions: None.
        '''
        return __version__
