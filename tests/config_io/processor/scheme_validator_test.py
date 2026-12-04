# -*- coding: UTF-8 -*-

'''
Module
    scheme_validator_test.py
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
    Unit tests for SchemeValidator class.
'''

from __future__ import annotations

from configparser import ConfigParser
from unittest import TestCase, main
from xml.etree.ElementTree import Element, fromstring

from ats_utilities.config_io.processor.scheme_validator import SchemeValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class SchemeValidatorTest(TestCase):
    '''
        Defines class SchemeValidatorTest with method(s).
        Tests SchemeValidator validation logic across flat, INI, and XML formats.
    '''

    def test_validate_flat_empty_scheme(self) -> None:
        '''
            Tests validate_flat returns True when scheme is empty.

            :exceptions: None.
        '''
        self.assertTrue(SchemeValidator.validate_flat({'any': 'val'}, {}))

    def test_validate_flat_valid_and_missing(self) -> None:
        '''
            Tests validate_flat with complete and incomplete flat mappings.

            :exceptions: None.
        '''
        scheme = {'hostname': '', 'port': ''}
        self.assertTrue(
            SchemeValidator.validate_flat({'hostname': 'localhost', 'port': '8080'}, scheme)
        )
        self.assertFalse(
            SchemeValidator.validate_flat({'hostname': 'localhost'}, scheme)
        )
        self.assertFalse(
            SchemeValidator.validate_flat('not_a_mapping', scheme)  # type: ignore
        )

    def test_validate_ini_empty_scheme(self) -> None:
        '''
            Tests validate_ini returns True when scheme is empty.

            :exceptions: None.
        '''
        self.assertTrue(SchemeValidator.validate_ini(ConfigParser(), {}))

    def test_validate_ini_sections_and_flat_keys(self) -> None:
        '''
            Tests validate_ini with missing section, missing option, and flat keys.

            :exceptions: None.
        '''
        config = ConfigParser()
        config.read_string('[ats_info]\nats_name = test\n')
        self.assertTrue(SchemeValidator.validate_ini(config, {'ats_name': 'ats_info'}))
        self.assertFalse(SchemeValidator.validate_ini(config, {'missing_key': 'ats_info'}))
        self.assertFalse(SchemeValidator.validate_ini(config, {'hostname': 'connection'}))
        self.assertTrue(SchemeValidator.validate_ini(config, {'ats_name': ''}))
        self.assertFalse(SchemeValidator.validate_ini(config, {'missing_flat': ''}))

    def test_validate_xml_empty_scheme(self) -> None:
        '''
            Tests validate_xml returns True when scheme is empty.

            :exceptions: None.
        '''
        self.assertTrue(SchemeValidator.validate_xml(Element('configuration'), {}))

    def test_validate_xml_valid_and_missing(self) -> None:
        '''
            Tests validate_xml with valid hierarchy and missing elements.

            :exceptions: None.
        '''
        scheme = {'__root__': 'ats_utility', 'ats_name': 'ats_info', 'verbose': ''}
        valid_root = fromstring(
            '<ats_utility><ats_info><ats_name>app</ats_name></ats_info>'
            '<verbose>True</verbose></ats_utility>'
        )
        self.assertTrue(SchemeValidator.validate_xml(valid_root, scheme))
        self.assertFalse(SchemeValidator.validate_xml(Element('ats_utility'), scheme))


if __name__ == '__main__':
    main()
