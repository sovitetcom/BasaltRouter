# test_basaltrouter.py
"""
Tests for BasaltRouter module.
"""

import unittest
from basaltrouter import BasaltRouter

class TestBasaltRouter(unittest.TestCase):
    """Test cases for BasaltRouter class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BasaltRouter()
        self.assertIsInstance(instance, BasaltRouter)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BasaltRouter()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
