# -*- coding: UTF-8 -*-

'''
Module
    proxy_reporter.py
Copyright
    Copyright (C) 2017 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    ats_utilities is free software: you can redistribute it and/or modify it
    under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    ats_utilities is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General
    Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Defines vreport decorator for automatic console logging via templates.
    Utility for proxy reporting that borrows IReporter from class instances
    and supports multiple message templates and variables.
'''

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from functools import wraps
from inspect import Signature, signature
from re import Pattern, compile as re_compile
from typing import Final, cast

from ats_utilities.exceptions.ats_runtime_error import ATSRuntimeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.reporter.theme.types import MessageKey
from ats_utilities.validation.context_error import raise_error

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


PLACEHOLDER_PATTERN: Final[Pattern[str]] = re_compile(r'\{([^}]+)\}')


def get_placeholder_value(
    self_instance: object,
    placeholder: str,
    func_name: str,
    result: object,
    bound_args: Mapping[str, object]
) -> object:
    '''
        Retrieves placeholder value from instance attributes, bound method arguments, or result.

        :param self_instance: The target class instance.
        :param placeholder: The template placeholder name.
        :param func_name: The decorated method name.
        :param result: The return value of the decorated method.
        :param bound_args: Bound argument mapping for the method call.
        :return: Resolved placeholder value or 'None'.
        :exceptions: None.
    '''
    instance_dict: dict[str, object] | None = getattr(self_instance, '__dict__', None)

    if instance_dict is not None:
        protected_name = f'_{placeholder}'

        if protected_name in instance_dict:
            return instance_dict[protected_name]

        if placeholder in instance_dict:
            return instance_dict[placeholder]

    if placeholder in bound_args:
        return bound_args[placeholder]

    if placeholder != func_name:
        return getattr(self_instance, placeholder, 'None')

    return result if result is not None else 'None'


def format_report_messages(
    compiled_templates: Sequence[tuple[str, tuple[str, ...]]],
    self_instance: object,
    func_name: str,
    result: object,
    bound_args: Mapping[str, object]
) -> list[str]:
    '''
        Formats all report message templates using resolved placeholder values.

        :param compiled_templates: Sequence of (template, placeholders) tuples.
        :param self_instance: The target class instance.
        :param func_name: The decorated method name.
        :param result: The return value of the decorated method.
        :param bound_args: Bound argument mapping for the method call.
        :return: List of formatted messages.
        :exceptions: None.
    '''
    final_messages: list[str] = []

    for template, placeholders in compiled_templates:
        format_context: dict[str, object] = {}

        for placeholder in placeholders:
            val = get_placeholder_value(
                self_instance, placeholder, func_name, result, bound_args
            )
            format_context[placeholder] = val if val is not None else 'None'

        try:
            final_messages.append(template.format(**format_context))

        except (KeyError, IndexError, ValueError, TypeError):
            final_messages.append(template)

    return final_messages


def vreport[F: Callable[..., object]](templates: str | list[str]) -> Callable[[F], F]:
    '''
        Decorator supporting class methods and property operations.
        Borrows the reporter object and verbose flag dynamically from the
        class instance to automatically format and report status messages.
        Supports single or multiple message templates with multiple variables.

        :param templates: The single template string or a list of template strings.
        :return: The wrapped function.
        :exceptions:
            | ATSValueError:     The decorator requires at least one argument.
            | ATSRuntimeError:   The decorator cannot be used on a standalone function.
            | ATSAttributeError: The class is required to provide a '_reporter' object to
            |                    use the @vreport decorator.
    '''
    message_templates: list[str] = [templates] if isinstance(templates, str) else templates

    if not message_templates:
        raise_error(
            fallback_context='vreport::decorator',
            fallback_msg='The decorator @vreport requires at least one argument',
            exc_context='vreport::decorator',
            exc_message=None,
            exc_class=ATSValueError
        )

    compiled_templates: tuple[tuple[str, tuple[str, ...]], ...] = tuple(
        (template, tuple(PLACEHOLDER_PATTERN.findall(template)))
        for template in message_templates
    )

    def decorator(func: F) -> F:
        func_signature: Signature = signature(func)

        @wraps(func)
        def wrapper(*args: object, **kwargs: object) -> object:
            self_instance = args[0] if args else None

            if self_instance is None:
                raise_error(
                    fallback_context='vreport::decorator',
                    fallback_msg=f'The decorator @vreport on {func.__name__} can only be used on class methods',
                    exc_context='vreport::decorator',
                    exc_message=None,
                    exc_class=ATSRuntimeError
                )

            class_name = self_instance.__class__.__name__
            context = f'{class_name.lower()}::{func.__name__}'

            context_bundle = getattr(self_instance, '_context', None)
            if context_bundle is None and hasattr(self_instance, 'get_context'):
                context_bundle = self_instance.get_context()

            if context_bundle is not None:
                reporter = context_bundle.reporter
                is_verbose = context_bundle.verbose
            else:
                reporter = getattr(self_instance, '_reporter', None)
                is_verbose = getattr(self_instance, '_verbose', False)

            if reporter is None:
                raise_error(
                    fallback_context='vreport::decorator',
                    fallback_msg=f'The class {class_name} must provide a reporter to use the @vreport decorator',
                    exc_context=context,
                    exc_message=None,
                    exc_class=ATSRuntimeError
                )

            # Executing the original method first to get updated state (critical for setters)
            result = func(*args, **kwargs)

            if is_verbose:
                bound = func_signature.bind(*args, **kwargs)
                bound.apply_defaults()
                final_messages: list[str] = format_report_messages(
                    compiled_templates, self_instance, func.__name__, result, bound.arguments
                )
                reporter.report(MessageKey.VERBOSE, final_messages)

            return result
        return cast(F, wrapper)
    return decorator
