# -*- coding: utf-8 -*-

'''
Module
    story_ats_reporter.py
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
    Use cases for ATS reporter.
'''

from logging import DEBUG
from ats_utilities.reporter.engine import Reporter
from ats_utilities.reporter.setup.factory import ReporterBundleFactory
from ats_utilities.reporter.theme.types import MessageKey

__author__ = 'Vladimir Roncevic'
__copyright__ = '(C) 2017 - 2027, https://vroncevic.github.io/ats_utilities'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/ats_utilities/blob/dev/LICENSE'
__version__ = '3.4.9'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Development'

reporter: Reporter = Reporter(own=ReporterBundleFactory.create_bundle())
reporter.get_bundle().logger.configure_output(level=DEBUG)

reporter.report(MessageKey.WARNING, ['Warning'])
print('simple test')
reporter.report(MessageKey.SUCCESS, ['Success'])
print('simple test')
reporter.report(MessageKey.ERROR, ['Error'])
print('simple test')
reporter.report(MessageKey.VERBOSE, ['Verbose'])
print('simple test')
