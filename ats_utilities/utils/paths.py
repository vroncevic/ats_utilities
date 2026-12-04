# -*- coding: UTF-8 -*-

'''
Module
    paths.py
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
    Defines POSIX path normalization, relative resolution, and exclusion matching utilities.
'''

from __future__ import annotations

from collections.abc import Sequence
from fnmatch import fnmatch
from pathlib import Path, PurePosixPath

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


def normalize_path(
    file_path: str,
    exc_context: str | None = None,
    exc_message: str | None = None,
    exc_class: type[BaseException] = ATSValueError
) -> str:
    '''
        Normalizes file paths and strips leading directory prefixes.

        :param file_path: The original path to clean up.
        :param exc_context: The context representation in string format.
        :param exc_message: The message to include in the exception message.
        :param exc_class: The exception class to raise if file_path is None.
        :return: The cleaned up relative path.
        :exceptions:
            | ATSTypeError: Parameter type validation failed.
            | Dynamically raises the provided exc_class (e.g., ATSValueError).
    '''
    if not file_path:
        raise_error(
            fallback_context='paths::normalize_path(...)',
            fallback_msg='the file path must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    istype(file_path, str, exc_context, exc_message)

    path_obj = PurePosixPath(file_path.replace('\\', '/'))

    if path_obj.drive:
        path_obj = PurePosixPath(*path_obj.parts[1:])

    clean_file_path = path_obj.as_posix()

    if clean_file_path.startswith('/'):
        clean_file_path = clean_file_path[1:]

    return clean_file_path


def resolve_relative_path(
    normalized_name: str,
    source_dir_clean: str,
    exc_context: str | None = None,
    exc_message: str | None = None,
    exc_class: type[BaseException] = ATSValueError
) -> str | None:
    '''
        Calculates relative path to the specified source directory.

        :param normalized_name: The cleaned name of the archive member.
        :param source_dir_clean: The cleaned source directory name.
        :param exc_context: The context representation in string format.
        :param exc_message: The message to include in the exception message.
        :param exc_class: The exception class to raise if value is None.
        :return: The relative path inside the source dir, or None if not matching.
        :exceptions:
            | ATSTypeError: Parameter type validation failed.
            | Dynamically raises the provided exc_class (e.g., ATSValueError).
    '''
    istype(normalized_name, str, exc_context, exc_message)
    istype(source_dir_clean, str, exc_context, exc_message)

    if not normalized_name:
        raise_error(
            fallback_context='paths::resolve_relative_path(...)',
            fallback_msg='the normalized name must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    if not source_dir_clean:
        raise_error(
            fallback_context='paths::resolve_relative_path(...)',
            fallback_msg='the source directory name must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    if normalized_name == source_dir_clean:
        return ''

    try:
        target = PurePosixPath(normalized_name)
        base = PurePosixPath(source_dir_clean)

        return target.relative_to(base).as_posix()

    except ValueError:
        return None


def is_excluded_path(
    rel_path: str,
    exclude_patterns: Sequence[str],
    exc_context: str | None = None,
    exc_message: str | None = None,
    exc_class: type[BaseException] = ATSValueError
) -> bool:
    '''
        Checks if a relative path matches any exclusion patterns.

        :param rel_path: The relative path to inspect.
        :param exclude_patterns: The sequence of glob patterns to exclude.
        :param exc_context: The context representation in string format.
        :param exc_message: The message to include in the exception message.
        :param exc_class: The exception class to raise if value is None.
        :return: True if the path should be excluded, False otherwise.
        :exceptions:
            | ATSTypeError: Parameter type validation failed.
            | Dynamically raises the provided exc_class (e.g., ATSValueError).
    '''
    if not rel_path:
        raise_error(
            fallback_context='paths::is_excluded_path(...)',
            fallback_msg='the relative path must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    if not exclude_patterns:
        raise_error(
            fallback_context='paths::is_excluded_path(...)',
            fallback_msg='the exclude patterns must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    istype(rel_path, str, exc_context, exc_message)
    istype(exclude_patterns, Sequence, exc_context, exc_message)

    path_obj = Path(rel_path)
    parts = path_obj.parts

    for pattern in exclude_patterns:
        posix_path = path_obj.as_posix()

        if fnmatch(posix_path, pattern) or any(fnmatch(part, pattern) for part in parts):
            return True

    return False
