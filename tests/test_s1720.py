# Korrekturen von TNKR

import unittest
import sys
import os
from unittest.mock import patch
import pytest

# Add the parent directory to the path so we can import the modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.s1720 import add_numbers, test_values as check_values

class TestS1720(unittest.TestCase):
    def test_add_numbers_positive(self):
        """Test adding two positive numbers"""
        self.assertEqual(add_numbers(2, 3), 5)
        self.assertEqual(add_numbers(0, 5), 5)
        
    def test_add_numbers_negative(self):
        """Test adding with negative numbers"""
        self.assertEqual(add_numbers(-1, 1), 0)
        self.assertEqual(add_numbers(-5, -3), -8)
    
    def test_add_numbers_float(self):
        """Test adding floating point numbers"""
        self.assertAlmostEqual(add_numbers(1.5, 2.5), 4.0)
        self.assertAlmostEqual(add_numbers(0.1, 0.2), 0.3, places=1)  # Handling floating point precision
    
    @patch('builtins.input', side_effect=['5', '3'])
    @patch('builtins.print')
    def test_main_function(self, mock_print, mock_input):
        """Test the main function with mocked input and output"""
        import src.s1720
        src.s1720.main()
        mock_print.assert_called_with("The sum is: 8.0")
    
    def test_test_values(self):
        check_values(True, True)
        with pytest.raises(AssertionError):
            check_values(False, True)
        with pytest.raises(AssertionError):
            check_values(False, False)
        with pytest.raises(AssertionError):
            check_values(True, False)

    def test_last_element(self):
        from src.s1720 import noncompliant
        self.assertEqual(noncompliant(), 3)

if __name__ == '__main__':
    unittest.main()
