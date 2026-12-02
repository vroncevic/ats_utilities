# -*- coding: UTF-8 -*-

'''
Module
    test_ichecker.py
Info
    Unit tests for IChecker protocol interface using standard unittest module.
'''

from __future__ import annotations

from unittest import TestCase, main
from unittest.mock import MagicMock

from ats_utilities.checker.ichecker import IChecker


class ConcreteChecker:
    '''Mock for IChecker'''

    def __init__(self, bundle: object) -> None:
        self._bundle = bundle

    def get_bundle(self) -> object:
        return self._bundle

    def update_bundle(self, bundle: object) -> bool:
        self._bundle = bundle
        return True

    def validates_parameters(self, parameters: object) -> bool:
        return bool(parameters)

    def is_initialized(self) -> bool:
        return True

    def __str__(self) -> str:
        return "ConcreteChecker"


class IncompleteChecker:
    '''Incomplete mock for IChecker'''

    def get_bundle(self) -> object:
        return None


class TestIChecker(TestCase):
    '''Test suite for IChecker using unittest framework.'''

    def setUp(self) -> None:
        '''Setup test environment and mock objects.'''
        self.mock_bundle = MagicMock()
        self.checker = ConcreteChecker(bundle=self.mock_bundle)

    def test_protocol_conformance(self) -> None:
        '''Test if class with all methods passes runtime_checkable check.'''
        self.assertTrue(isinstance(self.checker, IChecker))

    def test_protocol_non_conformance(self) -> None:
        '''Test if incomplete class fails isinstance check.'''
        incomplete = IncompleteChecker()
        self.assertFalse(isinstance(incomplete, IChecker))

    def test_get_bundle(self) -> None:
        '''Test get_bundle method.'''
        self.assertEqual(self.checker.get_bundle(), self.mock_bundle)

    def test_update_bundle(self) -> None:
        '''Test update_bundle method.'''
        new_bundle = MagicMock()
        result = self.checker.update_bundle(new_bundle)
        self.assertTrue(result)
        self.assertEqual(self.checker.get_bundle(), new_bundle)

    def test_validates_parameters(self) -> None:
        '''Test validates_parameters method.'''
        self.assertTrue(self.checker.validates_parameters({"param": "value"}))

    def test_is_initialized(self) -> None:
        '''Test is_initialized method.'''
        self.assertTrue(self.checker.is_initialized())

    def test_string_representation(self) -> None:
        '''Test __str__ method.'''
        self.assertEqual(str(self.checker), "ConcreteChecker")


if __name__ == '__main__':
    main()
