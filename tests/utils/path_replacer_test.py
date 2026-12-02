# -*- coding: UTF-8 -*-

'''
Module
    path_replacer_test.py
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
    Unit tests for path replacement utilities in ats_utilities.utils.path_replacer.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.utils.path_replacer import (
    apply_path_replacements, format_casing_by_match
)

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class PathReplacerTest(TestCase):
    '''
        Defines class PathReplacerTest with method(s).
        Tests format_casing_by_match and apply_path_replacements.
    '''

    def test_format_casing_by_match(self) -> None:
        '''
            Tests format_casing_by_match logic.

            :exceptions: None.
        '''
        self.assertEqual(format_casing_by_match('CLEAN', 'def', 'UPP', 'Cam', 'das', 'ctx'), 'UPP')
        self.assertEqual(format_casing_by_match('Clean', 'def', 'UPP', 'Cam', 'das', 'ctx'), 'Cam')
        self.assertEqual(format_casing_by_match('clean-str', 'def', 'UPP', 'Cam', 'das', 'ctx'), 'das')
        self.assertEqual(format_casing_by_match('clean_str', 'def', 'UPP', 'Cam', 'das', 'ctx'), 'def')

    def test_format_casing_by_match_exceptions(self) -> None:
        '''
            Tests format_casing_by_match error handling.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            format_casing_by_match('', 'def', 'UPP', 'Cam', 'das', 'ctx')
        with self.assertRaises(ATSValueError):
            format_casing_by_match('clean', '', 'UPP', 'Cam', 'das', 'ctx')
        with self.assertRaises(ATSValueError):
            format_casing_by_match('clean', 'def', '', 'Cam', 'das', 'ctx')
        with self.assertRaises(ATSValueError):
            format_casing_by_match('clean', 'def', 'UPP', '', 'das', 'ctx')
        with self.assertRaises(ATSValueError):
            format_casing_by_match('clean', 'def', 'UPP', 'Cam', '', 'ctx')
        with self.assertRaises(ATSTypeError):
            format_casing_by_match(123, 'def', 'UPP', 'Cam', 'das', 'ctx')  # type: ignore

    def test_apply_path_replacements(self) -> None:
        '''
            Tests apply_path_replacements logic.

            :exceptions: None.
        '''
        replacements = {'project_name': 'app_name'}
        vals = {
            'app_name': 'my_new_app',
            'app_name_upper': 'MY_NEW_APP',
            'app_name_camel': 'MyNewApp',
            'app_name_dashed': 'my-new-app',
        }

        self.assertEqual(apply_path_replacements('PROJECT-NAME/src', replacements, vals, 'ctx'), 'MY_NEW_APP/src')
        self.assertEqual(apply_path_replacements('project-name/src', replacements, vals, 'ctx'), 'my-new-app/src')
        self.assertEqual(apply_path_replacements('ProjectName/src', replacements, vals, 'ctx'), 'MyNewApp/src')
        self.assertEqual(apply_path_replacements('PROJECT_NAME/src', replacements, vals, 'ctx'), 'MY_NEW_APP/src')
        self.assertEqual(apply_path_replacements('project_name/src', replacements, vals, 'ctx'), 'my_new_app/src')
        self.assertEqual(
            apply_path_replacements('project_name/src', {'project_name': 'missing_var'}, vals, 'ctx'),
            'project_name/src'
        )
        self.assertEqual(
            apply_path_replacements('---/src', {'---': 'val'}, {'val': 'replacement'}, 'ctx'),
            'replacement/src'
        )

    def test_apply_path_replacements_exceptions(self) -> None:
        '''
            Tests apply_path_replacements error handling.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            apply_path_replacements('', {'a': 'b'}, {'b': 'c'}, 'ctx')
        with self.assertRaises(ATSValueError):
            apply_path_replacements('a', {}, {'b': 'c'}, 'ctx')
        with self.assertRaises(ATSValueError):
            apply_path_replacements('a', {'a': 'b'}, {}, 'ctx')
        with self.assertRaises(ATSTypeError):
            apply_path_replacements(123, {'a': 'b'}, {'b': 'c'}, 'ctx')  # type: ignore


if __name__ == '__main__':
    main()
