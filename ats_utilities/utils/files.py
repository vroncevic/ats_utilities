# -*- coding: UTF-8 -*-

'''
Module
    files.py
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
    Defines file existence and content writing utility functions.
'''

from __future__ import annotations

from pathlib import Path

from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.context_error import raise_error

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


def check_file_exists(
    file_path: str,
    exc_context: str | None = None,
    exc_message: str | None = None,
    exc_class: type[BaseException] = ATSValueError
) -> None:
    '''
        Checks if a file exists.

        :param file_path: The path to the file.
        :param exc_context: The context representation in string format.
        :param exc_message: The message to include in the exception message.
        :param exc_class: The exception class to raise if value is None.
        :exceptions:
            | ATSTypeError: Parameter type validation failed.
            | Dynamically raises the provided exc_class (e.g., ATSValueError).
    '''
    if not file_path:
        raise_error(
            fallback_context='files::check_file_exists(...)',
            fallback_msg='the file path must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    istype(file_path, str, exc_context, exc_message)

    if not Path(file_path).exists():
        raise_error(
            fallback_context='files::check_file_exists(...)',
            fallback_msg=f'the file at the provided path does not exist: {file_path}',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )


def write_content(
    file_path: str,
    content: str | bytes,
    exc_context: str | None = None,
    exc_message: str | None = None,
    exc_class: type[BaseException] = ATSValueError
) -> None:
    '''
        Writes string or bytes content to a file.

        :param file_path: The path to the target file.
        :param content: The text string or raw bytes to write.
        :param exc_context: The context representation in string format.
        :param exc_message: The message to include in the exception message.
        :param exc_class: The exception class to raise if value is None.
        :exceptions:
            | ATSTypeError: Parameter type validation failed.
            | Dynamically raises the provided exc_class (e.g., ATSValueError).
    '''
    if not file_path:
        raise_error(
            fallback_context='files::write_content(...)',
            fallback_msg='the file path must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    if not content:
        raise_error(
            fallback_context='files::write_content(...)',
            fallback_msg='the content must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    istype(file_path, str, exc_context, exc_message)
    istype(content, (str, bytes), exc_context, exc_message)

    target_path = Path(file_path)
    target_path.parent.mkdir(parents=True, exist_ok=True)

    if isinstance(content, str):
        target_path.write_text(content, encoding='utf-8')
    else:
        target_path.write_bytes(content)
