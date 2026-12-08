# test_blogengine.py
"""
Tests for blog-engine module.
"""

import unittest
from blogengine import blog-engine

class Testblog-engine(unittest.TestCase):
    """Test cases for blog-engine class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = blog-engine()
        self.assertIsInstance(instance, blog-engine)
        
    def test_run_method(self):
        """Test the run method."""
        instance = blog-engine()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
