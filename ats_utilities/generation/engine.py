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
    Defines the GeneratorManager class with attribute(s) and method(s).
    Provides an API for template-based generation of project files from .tgz archives.
'''

from __future__ import annotations

from logging import INFO

from ats_utilities.generation.setup.bundle import GeneratorBundle
from ats_utilities.generation.setup.validator import GeneratorBundleValidator
from ats_utilities.generation.data import GeneratorData
from ats_utilities.generation.data_validator import GeneratorDataValidator
from ats_utilities.generation.tar.data import TarData
from ats_utilities.generation.template_values import TemplateValuesPreparer
from ats_utilities.exceptions.ats_generator_error import ATSGeneratorError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.validation.check_value import not_satisfied
from ats_utilities.utils.reflection import to_str

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class GeneratorManager:
    '''
        Defines the GeneratorManager class with attribute(s) and method(s).
        Provides an API for template-based generation of project files from .tgz archives.

        It defines:

            :attributes:
                | _bundle - The immutable GeneratorBundle with context, scheme loader, and tar processor.
                | _is_initialized - The flag indicating if the generator manager is initialized.
            :methods:
                | __init__ - Initializes generator manager.
                | get_bundle - Returns the current generator configuration bundle.
                | update_bundle - Updates current generator configuration bundle.
                | generate - Generates project modules/files from a .tgz archive.
                | is_initialized - Checks if the generator manager is initialized.
                | __str__ - Returns the generator manager as a string representation.
    '''

    _bundle: GeneratorBundle
    _is_initialized: bool

    def __init__(self, own: GeneratorBundle) -> None:
        '''
            Initializes generator manager.

            :param own: The generator manager component bundle for generator.
            :exceptions:
                | ATSValueError: Generator manager component bundle must be provided and have proper values.
                | ATSTypeError:  Generator manager component bundle must be an instance of GeneratorBundle
                |                and its attributes must be instances of their respective types.
        '''
        self._is_initialized = False
        GeneratorBundleValidator.validate(own)
        self._bundle = own
        self._is_initialized = True

    def get_bundle(self) -> GeneratorBundle:
        '''
            Gets current generator configuration bundle.

            :return: The generator configuration bundle.
            :exceptions: None.
        '''
        return self._bundle

    def update_bundle(self, bundle: GeneratorBundle) -> bool:
        '''
            Updates generator configuration bundle.

            :param bundle: The generator configuration bundle.
            :return: True if generator configuration bundle is updated successfully.
            :exceptions: None.
        '''
        try:
            GeneratorBundleValidator.validate(bundle)
            self._bundle = bundle
            self._is_initialized = True

            return True

        except (ATSValueError, ATSTypeError):
            return False

    def generate(self, data: GeneratorData) -> bool:
        '''
            Generates project modules/files from a .tgz archive.

            :param data: The GeneratorManager data containing template generation parameters.
            :return: True if successful, otherwise False.
            :exceptions:
                | ATSValueError: The generator data must be provided and have proper values.
                | ATSTypeError:  The generator data must be an instance of GeneratorData and
                |                its attributes must be instances of their respective types.
        '''
        GeneratorDataValidator.validate(data)
        resolved_scheme = self._bundle.scheme_loader.load(data.scheme)
        project_scheme = resolved_scheme.get(data.template_key)

        ctx: str = 'generator::generate(...)'
        msg_template_key_not_found: str = f'the template_key {data.template_key} not found in scheme configuration'
        msg_source_dir_not_specified: str = f'the source_dir not specified for template_key {data.template_key}'

        not_satisfied(not project_scheme, ctx, msg_template_key_not_found)

        source_dir: str = project_scheme.get('source_dir')
        not_satisfied(not source_dir, ctx, msg_source_dir_not_specified)

        path_replacements: dict[str, str] = project_scheme.get('path_replacements', {})
        exclude_patterns: list[str] = project_scheme.get('exclude', [])

        vals: dict[str, str] = TemplateValuesPreparer.prepare(data.template_values)

        try:
            self._bundle.tar_processor.process(
                TarData(
                    archive_path=data.archive_path,
                    target_dir=data.target_dir,
                    source_dir=source_dir,
                    path_replacements=path_replacements,
                    exclude_patterns=exclude_patterns,
                    vals=vals
                )
            )

            return True

        except (ATSGeneratorError, ATSValueError, ATSTypeError, OSError, RuntimeError) as exc:
            self._bundle.context_bundle.logger.write_log(INFO, str(exc))
            return False

    def is_initialized(self) -> bool:
        '''
            Checks if generator manager is initialized.

            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        return all([
            self._is_initialized,
            self._bundle.scheme_loader.is_initialized(),
            self._bundle.tar_processor.is_initialized()
        ])

    def __str__(self) -> str:
        '''
            Returns the generator manager as a string representation.

            :return: The Generator manager as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
