# -*- coding: UTF-8 -*-

'''
Module
    iexpose_test.py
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
    Unit tests for IInfoExpose protocol.
'''

from __future__ import annotations

from unittest import TestCase, main

from ats_utilities.info.setup.expose import InfoExpose
from ats_utilities.info.setup.iexpose import IInfoExpose

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'


class IInfoExposeTest(TestCase):
    '''
        Defines unit tests for IInfoExpose protocol conformance.

        It defines:

            :methods:
                | test_protocol_conformance - Verifies InfoExpose satisfies IInfoExpose.
    '''

    def test_protocol_conformance(self) -> None:
        '''
            Verifies InfoExpose structurally satisfies IInfoExpose.

            :exceptions: None.
        '''
        self.assertIsInstance(InfoExpose, IInfoExpose)


if __name__ == '__main__':
    main()
