# -*- coding: UTF-8 -*-

'''
Module
    ivalidator_test.py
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
    Unit tests for IDataValidator protocol.
'''

from __future__ import annotations

import unittest
from ats_utilities.utils.data.ivalidator import IDataValidator

__author__: str = 'Vladimir Roncevic'
__copyright__: str = '(C) 2027, https://vroncevic.github.io/ats_utilities'
__credits__: list[str] = ['Vladimir Roncevic', 'Python Software Foundation']
__license__: str = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__: str = '3.4.9'
__maintainer__: str = 'Vladimir Roncevic'
__email__: str = 'elektron.ronca@gmail.com'
__status__: str = 'Development'


class DummyDataValidatorValid:
    '''Dummy class that implements IDataValidator completely.'''

    @classmethod
    def validate(cls, data: object) -> None:
        if data is None:
            raise ValueError("Data cannot be None")

    @classmethod
    def is_valid(cls, data: object) -> bool:
        try:
            cls.validate(data)
            return True
        except ValueError:
            return False


class DummyDataValidatorInvalid:
    '''Dummy class that does NOT implement IDataValidator.'''
    pass


class IDataValidatorTest(unittest.TestCase):
    '''
        Defines class IDataValidatorTest with method(s).
        Tests IDataValidator protocol behavior.

        It defines:

            :attributes: None.
            :methods:
                | test_isinstance_valid - Tests isinstance check with a valid implementation.
                | test_isinstance_invalid - Tests isinstance check with an invalid implementation.
    '''

    def test_isinstance_valid(self) -> None:
        '''
            Tests isinstance check with a valid implementation.

            :exceptions: None.
        '''
        dummy = DummyDataValidatorValid()
        self.assertIsInstance(dummy, IDataValidator)

    def test_isinstance_invalid(self) -> None:
        '''
            Tests isinstance check with an invalid implementation.

            :exceptions: None.
        '''
        dummy = DummyDataValidatorInvalid()
        self.assertNotIsInstance(dummy, IDataValidator)


if __name__ == "__main__":
    unittest.main()
