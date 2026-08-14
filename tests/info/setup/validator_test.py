# -*- coding: UTF-8 -*-

'''
Module
    validator_test.py
Copyright
    Copyright (C) 2017 - 2026 Vladimir Roncevic <elektron.ronca@gmail.com>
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
    Unit tests for InfoBundleValidator class.
'''

from __future__ import annotations

import unittest
from unittest.mock import MagicMock, patch

from ats_utilities.context.bundle import ContextBundle
from ats_utilities.exceptions import ATSTypeError, ATSValueError
from ats_utilities.info.build_date.ibuild_date import IBuildDate
from ats_utilities.info.setup.bundle import InfoBundle
from ats_utilities.info.setup.validator import InfoBundleValidator
from ats_utilities.info.info_ok.iinfo_ok import IInfoOk
from ats_utilities.info.licence.ilicence import ILicence
from ats_utilities.info.log_file.ilog_file import ILogFile
from ats_utilities.info.logo.ilogo import ILogo
from ats_utilities.info.name.iname import IName
from ats_utilities.info.organization.iorganization import IOrganization
from ats_utilities.info.repository.irepository import IRepository
from ats_utilities.info.use_github.iuse_github import IUseGitHub
from ats_utilities.info.version.iversion import IVersion


@patch("ats_utilities.info.setup.validator.ContextBundleValidator")
class ValidatorTest(unittest.TestCase):
    '''
        Defines class ValidatorTest with attribute(s) and method(s).
        Tests InfoBundleValidator logic.
    '''

    def _get_mocks(self) -> dict[str, MagicMock]:
        return {
            "name": MagicMock(spec=IName),
            "version": MagicMock(spec=IVersion),
            "licence": MagicMock(spec=ILicence),
            "build_date": MagicMock(spec=IBuildDate),
            "repository": MagicMock(spec=IRepository),
            "organization": MagicMock(spec=IOrganization),
            "use_github": MagicMock(spec=IUseGitHub),
            "logo": MagicMock(spec=ILogo),
            "log_file": MagicMock(spec=ILogFile),
            "info_ok": MagicMock(spec=IInfoOk),
            "context_bundle": MagicMock(spec=ContextBundle),
        }

    def test_validate_valid(self, mock_ctx_val: MagicMock) -> None:
        mocks = self._get_mocks()
        bundle = InfoBundle(**mocks)
        mock_ctx_val.validate.side_effect = None
        # Should not raise any exception
        InfoBundleValidator.validate(bundle)
        self.assertTrue(InfoBundleValidator.is_valid(bundle))

    def test_validate_invalid_none(self, mock_ctx_val: MagicMock) -> None:
        for key in self._get_mocks().keys():
            with self.subTest(key=key):
                mocks = self._get_mocks()
                mocks[key] = None  # type: ignore
                bundle = InfoBundle.__new__(InfoBundle)
                for k, v in mocks.items():
                    object.__setattr__(bundle, k, v)
                
                if key == "context_bundle":
                    mock_ctx_val.validate.side_effect = ATSValueError("context bundle error")
                else:
                    mock_ctx_val.validate.side_effect = None
                
                with self.assertRaises(ATSValueError):
                    InfoBundleValidator.validate(bundle)
        self.assertFalse(InfoBundleValidator.is_valid(bundle))

    def test_validate_invalid_type(self, mock_ctx_val: MagicMock) -> None:
        for key in self._get_mocks().keys():
            with self.subTest(key=key):
                mocks = self._get_mocks()
                mocks[key] = object()  # type: ignore
                bundle = InfoBundle.__new__(InfoBundle)
                for k, v in mocks.items():
                    object.__setattr__(bundle, k, v)

                if key == "context_bundle":
                    mock_ctx_val.validate.side_effect = ATSTypeError("context bundle type error")
                else:
                    mock_ctx_val.validate.side_effect = None

                with self.assertRaises(ATSTypeError):
                    InfoBundleValidator.validate(bundle)
        self.assertFalse(InfoBundleValidator.is_valid(bundle))


if __name__ == "__main__":
    unittest.main()
