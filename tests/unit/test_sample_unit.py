"""
Sample unit test to validate unit testing setup.
"""
import pytest


class TestSampleUnit:
    """Sample unit tests."""
    
    @pytest.mark.unit
    def test_basic_assertion(self):
        """Test basic assertion functionality."""
        assert 1 + 1 == 2
    
    @pytest.mark.unit
    def test_string_operations(self):
        """Test string operations."""
        text = "Hello World"
        assert text.upper() == "HELLO WORLD"
        assert text.lower() == "hello world"
        assert len(text) == 11
    
    @pytest.mark.unit
    def test_list_operations(self):
        """Test list operations."""
        numbers = [1, 2, 3, 4, 5]
        assert len(numbers) == 5
        assert sum(numbers) == 15
        assert max(numbers) == 5
        assert min(numbers) == 1
    
    @pytest.mark.unit
    def test_exception_handling(self):
        """Test exception handling."""
        with pytest.raises(ZeroDivisionError):
            result = 1 / 0
        
        with pytest.raises(ValueError):
            int("not_a_number")
    
    @pytest.mark.unit
    def test_with_fixtures(self, temp_dir, sample_config):
        """Test using fixtures in unit tests."""
        import os
        
        # Test temp_dir fixture
        assert os.path.exists(temp_dir)
        assert os.path.isdir(temp_dir)
        
        # Test sample_config fixture
        assert isinstance(sample_config, dict)
        assert 'version' in sample_config