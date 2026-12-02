# -*- coding: UTF-8 -*-

import unittest
from unittest.mock import MagicMock, patch
from collections.abc import Mapping

# Adjust imports according to your project structure
from ats_utilities.config_io.processor.json_processor import JSONProcessor


class TestJSONProcessor(unittest.TestCase):
    """Unit tests for the JSONProcessor class."""

    def setUp(self) -> None:
        """Set up standard schemas and test definitions."""
        self.sample_scheme = {
            "hostname": "",
            "port": "",
            "verbose": ""
        }
        self.valid_json_content = '{"hostname": "localhost", "port": "8080", "verbose": "True"}'

    def test_initialization_without_scheme(self) -> None:
        """Test instantiation with no validation scheme provided."""
        processor = JSONProcessor({})
        self.assertEqual(processor._data, {})
        self.assertEqual(processor._scheme, {})

    def test_initialization_with_scheme(self) -> None:
        """Test instantiation with an explicit validation scheme."""
        processor = JSONProcessor(scheme=self.sample_scheme)
        self.assertEqual(processor._data, {})
        self.assertEqual(processor._scheme, self.sample_scheme)

    def test_deserialize_with_valid_json_string(self) -> None:
        """Test deserialization with a valid JSON string that matches the scheme."""
        processor = JSONProcessor(scheme=self.sample_scheme)
        success = processor.deserialize(self.valid_json_content)

        self.assertTrue(success)
        expected_data = {"hostname": "localhost", "port": "8080", "verbose": "True"}
        self.assertEqual(processor.to_dict(), expected_data)

    def test_deserialize_invalid_json_format(self) -> None:
        """Test that deserialization catches JSONDecodeError and returns False."""
        processor = JSONProcessor({})
        invalid_json = '{"hostname": "localhost", "port": 8080,'  # Missing closing brace
        
        success = processor.deserialize(invalid_json)
        self.assertFalse(success)

    def test_deserialize_fails_validation_scheme(self) -> None:
        """Test that deserialization returns False if mandatory scheme fields are missing."""
        processor = JSONProcessor(scheme=self.sample_scheme)
        incomplete_json = '{"hostname": "localhost", "verbose": "False"}'  # Missing 'port'
        
        success = processor.deserialize(incomplete_json)
        self.assertFalse(success)

    def test_serialize_formats_with_indent(self) -> None:
        """Test that serialize exports inner data to a properly formatted JSON string."""
        processor = JSONProcessor({})
        processor._data = {"app": "auth", "debug": "false"}
        
        output = processor.serialize()
        # Verify it converts to valid JSON and includes the expected 4-space indent formatting
        self.assertIn('"app": "auth"', output)
        self.assertIn('    "debug": "false"', output)

    def test_update_data_success(self) -> None:
        """Test updating data fields that conform to the validation rules."""
        processor = JSONProcessor(scheme=self.sample_scheme)
        processor.deserialize(self.valid_json_content)

        updates = {"port": "9000", "verbose": "False"}
        success = processor.update_data(updates)

        self.assertTrue(success)
        self.assertEqual(processor.to_dict()["port"], "9000")
        self.assertEqual(processor.to_dict()["verbose"], "False")

    def test_update_data_rollback_on_failed_validation(self) -> None:
        """Test that an update rolls back completely if it violates validation requirements."""
        processor = JSONProcessor(scheme=self.sample_scheme)
        processor.deserialize(self.valid_json_content)

        with patch(
            'ats_utilities.config_io.processor.json_processor.SchemeValidator.validate_flat',
            return_value=False
        ):
            success = processor.update_data({"hostname": "new-host", "extra_key": "invalid"})

            self.assertFalse(success)
            self.assertEqual(processor.to_dict()["hostname"], "localhost")
            self.assertNotIn("extra_key", processor.to_dict())

    @patch("ats_utilities.config_io.processor.json_processor.to_str")
    def test_string_representation(self, mock_to_str: MagicMock) -> None:
        """Test that __str__ delegates representation parsing properly to reflection utilities."""
        processor = JSONProcessor({})
        mock_to_str.return_value = "JSONProcessor{data={}}"

        result = str(processor)
        mock_to_str.assert_called_once_with(processor)
        self.assertEqual(result, "JSONProcessor{data={}}")

    def test_to_dict_returns_defensive_copy(self) -> None:
        '''
            Verifies mutating the dictionary returned by to_dict does not mutate internal state.

            :exceptions: None.
        '''
        processor = JSONProcessor(scheme={})
        processor.deserialize('{"nested": {"key": "value"}}')
        exported = processor.to_dict()
        exported["nested"]["key"] = "tampered"
        self.assertEqual(processor.to_dict()["nested"]["key"], "value")


if __name__ == '__main__':
    unittest.main()
