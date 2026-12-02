# -*- coding: UTF-8 -*-

'''
Module
    template_values_test.py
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
    Unit tests for TemplateValuesPreparer class.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.generation.template_values import TemplateValuesPreparer

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class TemplateValuesPreparerTest(TestCase):
    '''
        Defines class TemplateValuesPreparerTest with method(s).
        Tests TemplateValuesPreparer logic.
    '''

    def test_prepare_case_variations(self) -> None:
        '''
            Tests computing dashed, camel, and upper case variations.

            :exceptions: None.
        '''
        result = TemplateValuesPreparer.prepare({'project_name': 'sample_project_module'})
        self.assertEqual(
            result,
            {
                'project_name': 'sample_project_module',
                'project_name_dashed': 'sample-project-module',
                'project_name_camel': 'SampleProjectModule',
                'project_name_upper': 'SAMPLE_PROJECT_MODULE'
            }
        )

    def test_prepare_predefined_variations(self) -> None:
        '''
            Tests preserving predefined case variations.

            :exceptions: None.
        '''
        result = TemplateValuesPreparer.prepare({
            'project_name': 'sample_project',
            'project_name_dashed': 'predefined-dashed',
            'project_name_camel': 'PredefinedCamel',
            'project_name_upper': 'PREDEFINED_UPPER'
        })
        self.assertEqual(result['project_name_dashed'], 'predefined-dashed')
        self.assertEqual(result['project_name_camel'], 'PredefinedCamel')
        self.assertEqual(result['project_name_upper'], 'PREDEFINED_UPPER')

    def test_prepare_invalid_inputs(self) -> None:
        '''
            Tests validation errors on missing or invalid inputs.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            TemplateValuesPreparer.prepare(None)  # type: ignore
        with self.assertRaises(ATSTypeError):
            TemplateValuesPreparer.prepare('invalid')  # type: ignore
        with self.assertRaises(ATSValueError):
            TemplateValuesPreparer.prepare({'version': '1.0.0'})
        with self.assertRaises(ATSValueError):
            TemplateValuesPreparer.prepare({'project_name': ''})

    def test_get_version(self) -> None:
        '''
            Tests get_version returns version string.

            :exceptions: None.
        '''
        self.assertIsInstance(TemplateValuesPreparer.get_version(), str)
        self.assertTrue(bool(TemplateValuesPreparer.get_version()))


if __name__ == '__main__':
    main()
