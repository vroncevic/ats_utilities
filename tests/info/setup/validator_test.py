# -*- coding: UTF-8 -*-

'''
Module
    validator_test.py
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
    Unit tests for InfoBundleValidator.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.context.factory import ContextBundleFactory
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.info.data import InfoData
from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.info.setup.validator import InfoBundleValidator

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.8'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class InfoBundleValidatorTest(TestCase):
    '''
        Defines unit tests for InfoBundleValidator.

        It defines:

            :methods:
                | test_valid_bundle - Verifies valid InfoBundle passes validation.
                | test_invalid_bundle - Verifies invalid bundle fails validation.
    '''

    def test_valid_bundle(self) -> None:
        '''
            Verifies valid InfoBundle passes validation.

            :exceptions: None.
        '''
        bundle = InfoBundle(
            data=InfoData(
                name='app',
                version='1.0',
                licence='GPL',
                build_date='2026',
                repository=None,
                organization=None,
                use_github=False,
                logo=None,
                log_file=None,
                info_ok=True
            ),
            context_bundle=ContextBundleFactory.create_bundle()
        )
        InfoBundleValidator.validate(bundle)
        self.assertTrue(InfoBundleValidator.is_valid(bundle))

    def test_invalid_bundle(self) -> None:
        '''
            Verifies None and wrong types fail validation.

            :exceptions: None.
        '''
        with self.assertRaises(ATSValueError):
            InfoBundleValidator.validate(None)  # type: ignore[arg-type]
        with self.assertRaises(ATSTypeError):
            InfoBundleValidator.validate('bad')  # type: ignore[arg-type]
        self.assertFalse(InfoBundleValidator.is_valid(None))  # type: ignore[arg-type]


if __name__ == '__main__':
    main()
