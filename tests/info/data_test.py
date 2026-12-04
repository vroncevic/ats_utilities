# -*- coding: UTF-8 -*-

'''
Module
    data_test.py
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
    Unit tests for InfoData immutable value object.
'''

from __future__ import annotations

from dataclasses import FrozenInstanceError
from types import MappingProxyType
from unittest import TestCase, main

from ats_utilities.info.data import InfoData

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoDataTest(TestCase):
    '''
        Defines unit tests for InfoData.

        It defines:

            :methods:
                | setUp - Prepares sample InfoData instance.
                | test_immutability - Verifies field values and frozen behavior.
                | test_to_dict - Verifies dictionary serialization.
                | test_to_config_mapping - Verifies ATS config mapping conversion.
    '''

    def setUp(self) -> None:
        '''
            Prepares sample InfoData instance.

            :exceptions: None.
        '''
        self.data = InfoData(
            name='mytool',
            version='1.0.0',
            licence='GPLv3',
            build_date='2026-12-01',
            repository=None,
            organization=None,
            use_github=True,
            logo=None,
            log_file=None,
            info_ok=True
        )

    def test_immutability(self) -> None:
        '''
            Verifies field values and frozen dataclass immutability.

            :exceptions: None.
        '''
        self.assertEqual(self.data.name, 'mytool')
        self.assertEqual(self.data.version, '1.0.0')
        self.assertTrue(self.data.use_github)
        self.assertTrue(self.data.info_ok)
        with self.assertRaises(FrozenInstanceError):
            self.data.name = 'other'  # type: ignore[misc]

    def test_to_dict(self) -> None:
        '''
            Verifies to_dict returns all dataclass fields.

            :exceptions: None.
        '''
        result = self.data.to_dict()
        self.assertEqual(result['name'], 'mytool')
        self.assertEqual(result['version'], '1.0.0')
        self.assertIn('info_ok', result)

    def test_to_config_mapping(self) -> None:
        '''
            Verifies to_config_mapping returns MappingProxyType without None entries.

            :exceptions: None.
        '''
        cfg = self.data.to_config_mapping()
        self.assertIsInstance(cfg, MappingProxyType)
        self.assertEqual(cfg['ats_name'], 'mytool')
        self.assertEqual(cfg['ats_version'], '1.0.0')
        self.assertTrue(cfg['ats_use_github_infrastructure'])
        self.assertTrue(cfg['ats_info_ok'])
        self.assertNotIn('ats_logo_path', cfg)


if __name__ == '__main__':
    main()
