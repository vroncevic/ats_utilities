# -*- coding: UTF-8 -*-

'''
Module
    path_replacer.py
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
    Defines casing-aware path template replacement utility functions.
'''

from __future__ import annotations

from collections.abc import Mapping
from functools import lru_cache
from re import IGNORECASE, Match, Pattern, compile as re_compile, escape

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


def format_casing_by_match(
    clean_str: str,
    default_val: str,
    upper_val: str,
    camel_val: str,
    dashed_val: str,
    exc_context: str | None = None,
    exc_message: str | None = None,
    exc_class: type[BaseException] = ATSValueError
) -> str:
    '''
        Formats a replacement value according to the casing style matched in clean_str.

        :param clean_str: The cleaned matched substring to analyze.
        :param default_val: The default replacement value.
        :param upper_val: The value in UPPER_CASE.
        :param camel_val: The value in CamelCase/PascalCase.
        :param dashed_val: The value in dashed-case.
        :param exc_context: The context representation in string format.
        :param exc_message: The message to include in the exception message.
        :param exc_class: The exception class to raise if value is None.
        :return: The replacement formatted in matching casing style.
        :exceptions:
            | ATSTypeError: Parameter type validation failed.
            | Dynamically raises the provided exc_class (e.g., ATSValueError).
    '''
    required_args: tuple[tuple[str, str], ...] = (
        (clean_str, 'the clean string must be provided'),
        (default_val, 'the default value must be provided'),
        (upper_val, 'the UPPERCASE value must be provided'),
        (camel_val, 'the camelCase/PascalCase value must be provided'),
        (dashed_val, 'the dashed-case value must be provided')
    )
    for val, msg in required_args:
        if not val:
            raise_error(
                fallback_context='path_replacer::format_casing_by_match(...)',
                fallback_msg=msg,
                exc_context=exc_context,
                exc_message=exc_message,
                exc_class=exc_class
            )
        istype(val, str, exc_context, exc_message)

    if clean_str.isupper():
        return upper_val

    if clean_str[0].isupper():
        return camel_val

    if '-' in clean_str:
        return dashed_val

    return default_val


@lru_cache(maxsize=128)
def compile_replacement_pattern(old_str: str) -> Pattern[str] | None:
    '''
        Compiles and caches the case-insensitive word-boundary replacement regex.

        :param old_str: The placeholder token to match in paths.
        :return: Compiled Pattern or None when token has no alphanumeric words.
        :exceptions: None.
    '''
    words = [w for w in old_str.replace('-', '_').split('_') if w]

    if not words:
        return None

    pattern_str = r'[-_]?'.join(escape(w) for w in words)
    return re_compile(rf'(?<![a-zA-Z0-9]){pattern_str}(?![a-zA-Z0-9])', IGNORECASE)


def apply_path_replacements(
    rel_path: str,
    path_replacements: Mapping[str, str],
    vals: Mapping[str, str],
    exc_context: str | None = None,
    exc_message: str | None = None,
    exc_class: type[BaseException] = ATSValueError
) -> str:
    '''
        Applies path replacements to a relative path using casing heuristics.

        :param rel_path: The original relative path.
        :param path_replacements: The string replacements mapping.
        :param vals: The computed template values.
        :param exc_context: The context representation in string format.
        :param exc_message: The message to include in the exception message.
        :param exc_class: The exception class to raise if value is None.
        :return: The replaced relative path.
        :exceptions:
            | ATSTypeError: Parameter type validation failed.
            | Dynamically raises the provided exc_class (e.g., ATSValueError).
    '''
    if not rel_path:
        raise_error(
            fallback_context='path_replacer::apply_path_replacements(...)',
            fallback_msg='the relative path must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    if not path_replacements:
        raise_error(
            fallback_context='path_replacer::apply_path_replacements(...)',
            fallback_msg='the path replacements must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    if not vals:
        raise_error(
            fallback_context='path_replacer::apply_path_replacements(...)',
            fallback_msg='the vals must be provided',
            exc_context=exc_context,
            exc_message=exc_message,
            exc_class=exc_class
        )

    istype(rel_path, str, exc_context, exc_message)
    istype(path_replacements, Mapping, exc_context, exc_message)
    istype(vals, Mapping, exc_context, exc_message)

    dest_rel_path = rel_path

    for old_str, var_name in path_replacements.items():
        replacement_val = vals.get(var_name)

        if replacement_val is None:
            continue

        pattern = compile_replacement_pattern(old_str)

        if pattern is None:
            dest_rel_path = dest_rel_path.replace(old_str, replacement_val)
            continue

        def replace_match(match: Match[str], val: str = replacement_val, name: str = var_name) -> str:
            clean_str = match.group(0).lstrip('-_')

            return format_casing_by_match(
                clean_str=clean_str,
                default_val=val,
                upper_val=vals.get(f'{name}_upper', val.upper()),
                camel_val=vals.get(f'{name}_camel', val),
                dashed_val=vals.get(f'{name}_dashed', val.replace('_', '-')),
                exc_context=exc_context
            )

        dest_rel_path = pattern.sub(replace_match, dest_rel_path)

    return dest_rel_path
