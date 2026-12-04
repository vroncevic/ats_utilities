# -*- coding: UTF-8 -*-

'''
Module
    engine_test.py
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
    Unit tests for InfoManager engine.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.context.factory import ContextBundleFactory
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.data import InfoData
from ats_utilities.info.engine import InfoManager
from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.info.setup.factory import InfoBundleFactory
from ats_utilities.info.setup.keys import InfoBundleKeys

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoManagerTest(TestCase):
    '''
        Defines unit tests for InfoManager.

        It defines:

            :methods:
                | setUp - Prepares default valid InfoBundle.
                | test_init_valid_and_invalid - Verifies initialization behavior.
                | test_get_bundle_and_get_info - Verifies bundle and info retrieval.
                | test_update_bundle_atomic - Verifies valid and invalid bundle updates preserve state.
                | test_is_initialized_and_str - Verifies status and string representation.
    '''

    def setUp(self) -> None:
        '''
            Prepares default valid InfoBundle for tests.

            :exceptions: None.
        '''
        self.context_bundle = ContextBundleFactory.create_bundle()
        self.info_cfg = {
            InfoBundleKeys.ATS_NAME: 'mytool',
            InfoBundleKeys.ATS_VERSION: '1.0.0',
            InfoBundleKeys.ATS_LICENCE: 'GPLv3',
            InfoBundleKeys.ATS_BUILD_DATE: '2026-12-01'
        }
        self.bundle = InfoBundleFactory.create_bundle({
            InfoBundleKeys.OPTION_INFO: self.info_cfg,
            InfoBundleKeys.OPTION_CONTEXT_BUNDLE: self.context_bundle
        })

    def test_init_valid_and_invalid(self) -> None:
        '''
            Verifies initialization with valid and invalid bundles.

            :exceptions: None.
        '''
        manager = InfoManager(self.bundle)
        self.assertTrue(manager.is_initialized())
        with self.assertRaises(ATSValueError):
            InfoManager(None)  # type: ignore[arg-type]
        with self.assertRaises(ATSTypeError):
            InfoManager('invalid')  # type: ignore[arg-type]

    def test_get_bundle_and_get_info(self) -> None:
        '''
            Verifies get_bundle and get_info return expected immutable data.

            :exceptions: None.
        '''
        manager = InfoManager(self.bundle)
        self.assertIs(manager.get_bundle(), self.bundle)
        info = manager.get_info()
        self.assertEqual(info[InfoBundleKeys.ATS_NAME], 'mytool')
        self.assertEqual(info[InfoBundleKeys.ATS_VERSION], '1.0.0')

    def test_update_bundle_atomic(self) -> None:
        '''
            Verifies failed update_bundle preserves previous valid state and initialization flag.

            :exceptions: None.
        '''
        manager = InfoManager(self.bundle)
        self.assertFalse(manager.update_bundle(None))  # type: ignore[arg-type]
        self.assertTrue(manager.is_initialized())
        self.assertIs(manager.get_bundle(), self.bundle)

        new_bundle = InfoBundle(
            data=InfoData(
                name='newtool',
                version='2.0.0',
                licence='MIT',
                build_date='2026',
                repository=None,
                organization=None,
                use_github=False,
                logo=None,
                log_file=None,
                info_ok=True
            ),
            context_bundle=self.context_bundle
        )
        self.assertTrue(manager.update_bundle(new_bundle))
        self.assertEqual(manager.get_info()[InfoBundleKeys.ATS_NAME], 'newtool')

    def test_is_initialized_and_str(self) -> None:
        '''
            Verifies is_initialized reflects info_ok and __str__ returns string representation.

            :exceptions: None.
        '''
        incomplete_bundle = InfoBundle(
            data=InfoData(
                name='partial',
                version='1.0.0',
                licence='GPLv3',
                build_date='2026',
                repository=None,
                organization=None,
                use_github=False,
                logo=None,
                log_file=None,
                info_ok=False
            ),
            context_bundle=self.context_bundle
        )
        manager = InfoManager(incomplete_bundle)
        self.assertFalse(manager.is_initialized())
        self.assertIn('InfoManager', str(manager))


if __name__ == '__main__':
    main()
