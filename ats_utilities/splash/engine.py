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
    Defines the SplashManager class with attribute(s) and method(s).
    Provides an API for splash screen with hyperlinks.
'''

from __future__ import annotations

from time import sleep
from sys import stdout

from ats_utilities.splash.setup.bundle import SplashBundle
from ats_utilities.splash.setup.validator import SplashBundleValidator
from ats_utilities.splash.data import CenterData
from ats_utilities.splash.terminal.line_formatter import LineFormatter
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.utils.reflection import to_str
from ats_utilities.validation.check_value import not_satisfied

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class SplashManager:
    '''
        Defines the SplashManager class with attribute(s) and method(s).
        Provides an API for splash screen with hyperlinks.

        It defines:

            :attributes:
                | _is_initialized - Indicates if splasher component is initialized.
                | _show_splash - Indicates if splasher should be shown.
                | _bundle - The immutable SplashBundle containing splash components.
            :methods:
                | __init__ - Initializes splash manager.
                | get_bundle - Returns the current splash manager configuration bundle.
                | update_bundle - Updates splash manager configuration bundle.
                | show - Shows the splash screen.
                | is_initialized - Checks if splash manager is initialized.
                | __str__ - Returns the splash manager as a string representation.
    '''

    _is_initialized: bool
    _show_splash: bool
    _bundle: SplashBundle

    def __init__(self, own: SplashBundle) -> None:
        '''
            Initializes splash manager.

            :param own: The splash manager bundle.
            :exceptions:
                | ATSValueError: Splash bundle must be provided and have proper values.
                | ATSTypeError:  Splash bundle must be an instance of SplashBundle
                |                and its attributes must be instances of their
                |                respective interfaces and types.
        '''
        self._is_initialized = False
        self._show_splash = False
        SplashBundleValidator.validate(own)
        self._bundle = own
        self._show_splash = own.splash_property.is_settings_enabled()
        self._is_initialized = True

    def get_bundle(self) -> SplashBundle:
        '''
            Gets current splash manager configuration bundle.

            :return: The splash manager bundle.
            :exceptions: None.
        '''
        return self._bundle

    def update_bundle(self, bundle: SplashBundle) -> bool:
        '''
            Updates splash manager configuration bundle.

            :param bundle: The splash manager bundle.
            :return: True if the configuration was successfully updated, False otherwise.
            :exceptions: None.
        '''
        try:
            SplashBundleValidator.validate(bundle)
            self._bundle = bundle
            self._show_splash = bundle.splash_property.is_settings_enabled()
            self._is_initialized = True

            return True

        except (ATSValueError, ATSTypeError):
            return False

    def show(self) -> None:
        '''
            Shows the splash screen.

            :exceptions:
                | ATSValueError: Logo file is invalid.
        '''
        if not self._show_splash:
            return

        size: tuple[object, ...] = self._bundle.terminal_property.size()
        stdout.write('\n\n')

        logo_lines: list[str] = []
        logo_path: str | None = self._bundle.splash_property.get_logo()
        if logo_path is not None:
            try:
                with open(logo_path, 'r', encoding='utf-8') as scr:
                    logo_lines = [line.rstrip() for line in scr if line.rstrip()]

            except (OSError, UnicodeDecodeError) as exc:
                ctx: str = 'splasher::show(...)'
                msg: str = f'the logo file content is invalid {exc}'
                not_satisfied(True, ctx, msg)

        logo_position: CenterData = CenterData(columns=int(size[1]), additional_shifter=0)
        for processed_line in logo_lines:
            LineFormatter.write_centered(logo_position, processed_line)

        position: CenterData = CenterData(columns=int(size[1]), additional_shifter=2)
        LineFormatter.write_centered(position, self._bundle.ext.get_info_text())
        LineFormatter.write_centered(position, self._bundle.ext.get_issue_text())
        LineFormatter.write_centered(position, self._bundle.ext.get_author_text())
        stdout.write('\n\n')

        for i in range(0, int(size[1]) - int(int(size[1]) / 2)):
            self._bundle.pb.set_and_plot(i + 1, int(size[1]))
            sleep(0.01)

        stdout.write('\n')

    def is_initialized(self) -> bool:
        '''
            Checks if splash manager is initialized.

            :return: True if successful, otherwise False.
            :exceptions: None.
        '''
        return self._is_initialized

    def __str__(self) -> str:
        '''
            Returns the splash manager as a string representation.

            :return: The Splash manager as a string representation.
            :exceptions: None.
        '''
        return to_str(self)
