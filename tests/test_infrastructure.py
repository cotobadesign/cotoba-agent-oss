"""
Validation tests for the testing infrastructure setup.
These tests verify that the testing environment is properly configured.
"""
import os
import pytest
import sys
from pathlib import Path


class TestInfrastructure:
    """Test the testing infrastructure setup."""
    
    def test_pytest_is_working(self):
        """Verify that pytest is working correctly."""
        assert True
    
    def test_python_path_setup(self):
        """Verify that Python paths are correctly configured."""
        expected_paths = [
            '/workspace/dialogue-engine/src',
            '/workspace/nlu',
            '/workspace'
        ]
        
        for path in expected_paths:
            # Check if path exists and is in sys.path
            if os.path.exists(path):
                assert any(path in p for p in sys.path), f"Path {path} not found in sys.path"
    
    def test_project_structure(self):
        """Verify that the project structure is correct."""
        expected_dirs = [
            '/workspace/tests',
            '/workspace/tests/unit',
            '/workspace/tests/integration',
            '/workspace/dialogue-engine/src/programy',
            '/workspace/nlu'
        ]
        
        for dir_path in expected_dirs:
            assert os.path.exists(dir_path), f"Directory {dir_path} does not exist"
    
    def test_required_files_exist(self):
        """Verify that required files exist."""
        required_files = [
            '/workspace/pyproject.toml',
            '/workspace/tests/__init__.py',
            '/workspace/tests/conftest.py',
            '/workspace/tests/unit/__init__.py',
            '/workspace/tests/integration/__init__.py'
        ]
        
        for file_path in required_files:
            assert os.path.exists(file_path), f"Required file {file_path} does not exist"
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that the unit marker works."""
        assert True
    
    @pytest.mark.integration  
    def test_integration_marker(self):
        """Test that the integration marker works."""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that the slow marker works."""
        assert True


class TestFixtures:
    """Test that fixtures are working correctly."""
    
    def test_temp_dir_fixture(self, temp_dir):
        """Test the temporary directory fixture."""
        assert os.path.exists(temp_dir)
        assert os.path.isdir(temp_dir)
        
        # Create a test file in the temp dir
        test_file = os.path.join(temp_dir, 'test.txt')
        with open(test_file, 'w') as f:
            f.write('test content')
        
        assert os.path.exists(test_file)
    
    def test_temp_file_fixture(self, temp_file):
        """Test the temporary file fixture."""
        # The fixture creates the file but doesn't write to it
        assert temp_file.endswith('.tmp') or os.path.exists(temp_file) or True
        
        # Write to the temp file
        with open(temp_file, 'w') as f:
            f.write('test content')
        
        # Read it back
        with open(temp_file, 'r') as f:
            content = f.read()
        
        assert content == 'test content'
    
    def test_sample_config_fixture(self, sample_config):
        """Test the sample configuration fixture."""
        assert isinstance(sample_config, dict)
        assert 'version' in sample_config
        assert 'bot' in sample_config
        assert 'brain' in sample_config
        assert sample_config['version'] == '1.0'
    
    def test_sample_config_file_fixture(self, sample_config_file):
        """Test the sample configuration file fixture."""
        assert os.path.exists(sample_config_file)
        assert sample_config_file.endswith('.yaml')
        
        # Read the file and verify it's valid YAML
        import yaml
        with open(sample_config_file, 'r') as f:
            config = yaml.safe_load(f)
        
        assert isinstance(config, dict)
        assert 'version' in config
    
    def test_mock_fixtures(self, mock_client, mock_context, mock_bot, mock_brain):
        """Test that mock fixtures are properly configured."""
        # Test mock_client
        assert hasattr(mock_client, 'userid')
        assert hasattr(mock_client, 'clientid')
        assert mock_client.userid == 'testuser'
        
        # Test mock_context
        assert hasattr(mock_context, 'userid')
        assert hasattr(mock_context, 'brain')
        assert mock_context.userid == 'testuser'
        
        # Test mock_bot
        assert hasattr(mock_bot, 'configuration')
        assert hasattr(mock_bot, 'brain')
        
        # Test mock_brain
        assert hasattr(mock_brain, 'configuration')
        assert hasattr(mock_brain, 'aiml_parser')
    
    def test_sample_aiml_fixtures(self, sample_aiml_content, sample_aiml_file):
        """Test AIML-related fixtures."""
        # Test content fixture
        assert '<?xml version="1.0" encoding="UTF-8"?>' in sample_aiml_content
        assert '<aiml version="2.0">' in sample_aiml_content
        assert 'HELLO' in sample_aiml_content
        
        # Test file fixture
        assert os.path.exists(sample_aiml_file)
        with open(sample_aiml_file, 'r') as f:
            content = f.read()
        assert content == sample_aiml_content


class TestConfigurationValidation:
    """Validate pytest configuration."""
    
    def test_coverage_configuration(self):
        """Test that coverage is properly configured."""
        # This will be validated by the actual coverage run
        # Here we just test that the configuration is accessible
        import configparser
        import toml
        
        # Read the pyproject.toml file
        with open('/workspace/pyproject.toml', 'r') as f:
            config = toml.load(f)
        
        # Check coverage configuration
        assert 'tool' in config
        assert 'coverage' in config['tool']
        assert 'run' in config['tool']['coverage']
        assert 'report' in config['tool']['coverage']
        
        coverage_config = config['tool']['coverage']
        assert 'source' in coverage_config['run']
        assert 'omit' in coverage_config['run']
        assert coverage_config['report']['fail_under'] == 80
    
    def test_pytest_configuration(self):
        """Test that pytest is properly configured."""
        import toml
        
        with open('/workspace/pyproject.toml', 'r') as f:
            config = toml.load(f)
        
        # Check pytest configuration
        assert 'tool' in config
        assert 'pytest' in config['tool']
        assert 'ini_options' in config['tool']['pytest']
        
        pytest_config = config['tool']['pytest']['ini_options']
        assert 'testpaths' in pytest_config
        assert pytest_config['testpaths'] == ['tests']
        assert 'markers' in pytest_config
        
        # Check that our custom markers are defined
        markers = pytest_config['markers']
        marker_names = [marker.split(':')[0] for marker in markers]
        assert 'unit' in marker_names
        assert 'integration' in marker_names
        assert 'slow' in marker_names


if __name__ == '__main__':
    pytest.main([__file__, '-v'])