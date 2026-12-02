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
    Defines the Loader class with attribute(s) and method(s).
    Provides an API for loading configuration from file and deploying as object.
    2nd level of configuration loader implementation.
'''

from __future__ import annotations

from ats_utilities.context.bundle import ContextBundle
from ats_utilities.config_io.setup.bundle import ConfigIOBundle
from ats_utilities.config_io.setup.validator import ConfigIOBundleValidator
from ats_utilities.config_io.iconf_file import IConfFile
from ats_utilities.config_io.data import FileData
from ats_utilities.config_io.conf_file import ConfFile
from ats_utilities.config_io.processor.iconfig_processor import IConfigProcessor
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class Loader:
    '''
        Provides an API for loading configuration from file and deploying as object.
        2nd level of configuration loader implementation.

        It defines:

            :attributes:
                | _context - The context bundle.
                | _processor - The processor interface.
                | _conf_file - The configuration file interface.

            :methods:
                | __init__ - Constructor.
                | get_context - Gets context.
                | load_configuration - Loads configuration from file.
                | __str__ - Returns the loader as a string representation.
    '''

    _context: ContextBundle
    _processor: IConfigProcessor
    _conf_file: IConfFile

    def __init__(self, own: ConfigIOBundle) -> None:
        '''
            Constructor.

            :param own: The ConfigIOBundle.
            :exceptions:
                | ATSValueError: The config bundle must be provided and have proper values.
                | ATSTypeError:  The config bundle must be an instance of ConfigIOBundle and its
                |                attributes must be instances of their respective types.
        '''
        ConfigIOBundleValidator.validate(own)
        self._context = own.context_bundle
        self._processor = own.processor
        self._conf_file = ConfFile(
            FileData(
                file_path=own.file_path,
                file_mode=own.READ_MODE,
                context_bundle=self._context
            )
        )

    def get_context(self) -> ContextBundle:
        '''
            Returns the context.

            :return: The context.
            :exceptions: None.
        '''
        return self._context

    def load_configuration(self) -> dict[str, object]:
        '''
            Loads configuration from file and returns dictionary with configuration content.

            :return: The configuration dictionary.
            :exceptions: None.
        '''
        content: str | None = None

        try:
            with self._conf_file as config_file:
                if config_file:
                    content = config_file.read()

        except (ATSValueError, ATSTypeError, OSError, UnicodeDecodeError):
            return {}

        if content is None:
            return {}

        if self._processor.deserialize(content):
            return self._processor.to_dict()

        return {}

    def __str__(self) -> str:
        '''
            Returns the loader as a string representation.

            :return: The Loader as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
