import pytest
import numpy as np
import sys
import os
import data_preprocessing
import model


# this is just to drill in the unit testing concepts. In real life, you probably wouldn't use unit tests for something so simple.
class TestDataPreprocessing:
    """Test cases for data shapes only"""
    
    def test_original_data_shapes(self):
        """Test that X and y have correct shapes"""
        # Check original data shapes after BMI selection
        assert data_preprocessing.X.shape == (442,2)
        assert data_preprocessing.y.shape == (442,)
    def test_correct_features(self):
        """Test that the correct features are selected"""
        assert data_preprocessing.features == "bmi age"
    
    


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v"])
