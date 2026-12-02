# -*- coding: UTF-8 -*-

'''
Module
    test_iparser_strategy.py
Info
    Unit tests for IParserStrategy protocol interface using unittest.
'''

from __future__ import annotations

from collections.abc import Sequence
from unittest import TestCase, main

from ats_utilities.option.strategy.iparser_strategy import IParserStrategy


class MockNamespace:
    '''Helper class for representing parsed results.'''
    def __init__(self, **kwargs: object) -> None:
        self.__dict__.update(kwargs)


class ConcreteParserStrategy:
    '''Mock implementation of IParserStrategy protocol for testing purposes.'''

    def __init__(self) -> None:
        self.arguments: list[tuple[tuple[str, ...], dict[str, object]]] = []
        self.registered_commands: list[object] = []

    def add_argument(self, *args: str, **kwargs: object) -> None:
        self.arguments.append((args, kwargs))

    def parse(self, arguments: list[str], known_only: bool = False) -> MockNamespace:
        return MockNamespace(raw_args=arguments, known_only=known_only)

    def register_commands(self, commands: Sequence[object]) -> None:
        self.registered_commands.extend(commands)

    def parse_command(self, arguments: list[str] | None = None) -> dict[str, object]:
        return {"command": "run", "parsed_args": arguments or []}

    def __str__(self) -> str:
        return "ConcreteParserStrategy"


class IncompleteParserStrategy:
    '''Incomplete class that is missing key protocol methods.'''

    def add_argument(self, *args: str, **kwargs: object) -> None:
        return None


class TestIParserStrategy(TestCase):
    '''Test suite for IParserStrategy protocol using the unittest framework.'''

    def setUp(self) -> None:
        '''Prepares test environment and instance before each test.'''
        self.strategy = ConcreteParserStrategy()

    def test_protocol_conformance(self) -> None:
        '''Tests that the class with all methods passes the runtime_checkable check.'''
        self.assertTrue(isinstance(self.strategy, IParserStrategy))

    def test_protocol_non_conformance(self) -> None:
        '''Tests that the incomplete class fails the isinstance check.'''
        incomplete = IncompleteParserStrategy()
        self.assertFalse(isinstance(incomplete, IParserStrategy))

    def test_add_argument(self) -> None:
        '''Tests the add_argument method for adding options.'''
        self.strategy.add_argument("-f", "--file", type=str, required=True)
        self.assertEqual(len(self.strategy.arguments), 1)
        args, kwargs = self.strategy.arguments[0]
        self.assertEqual(args, ("-f", "--file"))
        self.assertEqual(kwargs, {"type": str, "required": True})

    def test_parse(self) -> None:
        '''Tests the parse method with and without known_only flag.'''
        res = self.strategy.parse(["--file", "test.txt"], known_only=True)
        self.assertEqual(res.raw_args, ["--file", "test.txt"])
        self.assertTrue(res.known_only)

    def test_register_commands(self) -> None:
        '''Tests the register_commands method for registering subcommands.'''
        cmds = ["build", "test", "deploy"]
        self.strategy.register_commands(cmds)
        self.assertEqual(self.strategy.registered_commands, cmds)

    def test_parse_command(self) -> None:
        '''Tests the parse_command method for processing CLI subcommands.'''
        res = self.strategy.parse_command(["build", "--verbose"])
        self.assertEqual(res["command"], "run")
        self.assertEqual(res["parsed_args"], ["build", "--verbose"])

    def test_string_representation(self) -> None:
        '''Tests the __str__ method.'''
        self.assertEqual(str(self.strategy), "ConcreteParserStrategy")


if __name__ == '__main__':
    main()
