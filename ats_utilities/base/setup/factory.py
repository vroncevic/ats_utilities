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
    Factory for creating base bundle.
'''

from __future__ import annotations

from os.path import dirname

from ats_utilities.base.setup.bundle import BaseBundle
from ats_utilities.base.setup.options import BaseBundleOptions
from ats_utilities.base.setup.keys import BaseBundleKeys
from ats_utilities.base.setup.opt_validator import BaseBundleOptionsValidator
from ats_utilities.base.setup.dependencies import BaseBundleDependencies
from ats_utilities.base.setup.registry import BaseBundleRegistry
from ats_utilities.context.bundle import ContextBundle
from ats_utilities.config_io.loader.engine import Loader
from ats_utilities.config_io.setup.factory import ConfigIOBundleFactory
from ats_utilities.config_io.setup.options import ConfigIOBundleOptions
from ats_utilities.info.engine import InfoManager
from ats_utilities.info.imanager import IInfoManager
from ats_utilities.info.setup.factory import InfoBundleFactory
from ats_utilities.info.setup.keys import InfoBundleKeys
from ats_utilities.info.setup.options import InfoBundleOptions
from ats_utilities.option.engine import OptionManager
from ats_utilities.option.imanager import IOptionManager
from ats_utilities.option.setup.factory import OptionBundleFactory
from ats_utilities.option.setup.options import OptionBundleOptions
from ats_utilities.splash.engine import SplashManager
from ats_utilities.splash.imanager import ISplashManager
from ats_utilities.splash.setup.factory import SplashBundleFactory
from ats_utilities.splash.setup.options import SplashBundleOptions
from ats_utilities.generation.engine import GeneratorManager
from ats_utilities.generation.imanager import IGeneratorManager
from ats_utilities.generation.setup.factory import GeneratorBundleFactory
from ats_utilities.generation.setup.options import GeneratorBundleOptions
from ats_utilities.utils.dicts import get_first_available

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class BaseBundleFactory:
    '''
        Factory for creating base bundle.

        It defines:

            :methods:
                | create_bundle - Creates a base bundle using configuration options.
                | get_version - Returns the factory version.
    '''

    @classmethod
    def create_bundle(cls, options: BaseBundleOptions) -> BaseBundle:
        '''
            Creates a base bundle using configuration options.

            :param options: The creation options/parameters for the bundle.
            :return: The base bundle.
            :exceptions:
                | ATSValueError: The base bundle options must be provided and have proper values.
                | ATSTypeError:  The base bundle options must be an instance of Mapping and its
                |                attributes must be instances of their respective types.
                | ATSValueError: The base bundle dependencies must be provided and have proper values.
                | ATSTypeError:  The base bundle dependencies must be an instance of Mapping and its
                |                attributes must be instances of their respective types.
                | ATSValueError: The base bundle for base engine must be provided and have proper values.
                | ATSTypeError:  The base bundle for base engine must be an instance of BaseBundle and its
                |                attributes must be instances of their respective interfaces and types.
        '''
        BaseBundleOptionsValidator.validate(options)

        info_file: str = options.get(BaseBundleKeys.OPTION_INFO_FILE)
        use_generator: bool = options.get(BaseBundleKeys.OPTION_USE_GENERATOR)
        context_bundle: ContextBundle = options.get(BaseBundleKeys.OPTION_CONTEXT_BUNDLE)

        config_loader: Loader = Loader(
            own=ConfigIOBundleFactory.create_bundle(
                options=ConfigIOBundleOptions(file_path=info_file, scheme={}, context_bundle=context_bundle)
            )
        )
        config_data: dict[str, object] = config_loader.load_configuration()
        log_file: str = get_first_available(config_data, ('ats_log_path', 'ats_log_file'))

        if log_file:
            context_bundle.logger.configure_output(log_file=log_file)

        logo_path: object = config_data.get(InfoBundleKeys.ATS_LOGO_PATH)
        if isinstance(logo_path, str) and logo_path:
            config_data[InfoBundleKeys.ATS_LOGO_PATH] = f'{dirname(info_file)}/{logo_path}'

        info_manager: IInfoManager = InfoManager(
            own=InfoBundleFactory.create_bundle(
                options=InfoBundleOptions(info=config_data, context_bundle=context_bundle)
            )
        )

        splash_manager: ISplashManager = SplashManager(
            own=SplashBundleFactory.create_bundle(
                options=SplashBundleOptions(prop=info_manager.get_info(), context_bundle=context_bundle)
            )
        )

        option_manager: IOptionManager = OptionManager(
            own=OptionBundleFactory.create_bundle(
                options=OptionBundleOptions(parameters=info_manager.get_info(), context_bundle=context_bundle)
            )
        )

        generation_manager: IGeneratorManager | None = GeneratorManager(
            own=GeneratorBundleFactory.create_bundle(
                options=GeneratorBundleOptions(context_bundle=context_bundle)
            )
        ) if use_generator else None

        context_bundle.logger.configure_output(stop_buffering=True)

        return BaseBundleRegistry.create_bundle(
            BaseBundleDependencies(
                context_bundle=context_bundle,
                info_manager=info_manager,
                option_manager=option_manager,
                splash_manager=splash_manager,
                generation_manager=generation_manager
            )
        )

    @classmethod
    def get_version(cls) -> str:
        '''
            Returns the factory version.

            :return: The factory version.
            :exceptions: None.
        '''
        return __version__
