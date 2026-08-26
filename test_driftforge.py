# test_driftforge.py
"""
Tests for DriftForge module.
"""

import unittest
from driftforge import DriftForge

class TestDriftForge(unittest.TestCase):
    """Test cases for DriftForge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DriftForge()
        self.assertIsInstance(instance, DriftForge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DriftForge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
