"""
Sample integration test to validate integration testing setup.
"""
import pytest
import os
import yaml


class TestSampleIntegration:
    """Sample integration tests."""
    
    @pytest.mark.integration
    def test_file_system_integration(self, temp_dir):
        """Test file system operations integration."""
        test_file = os.path.join(temp_dir, 'integration_test.txt')
        test_content = "Integration test content"
        
        # Write to file
        with open(test_file, 'w') as f:
            f.write(test_content)
        
        # Verify file exists
        assert os.path.exists(test_file)
        
        # Read from file
        with open(test_file, 'r') as f:
            content = f.read()
        
        assert content == test_content
    
    @pytest.mark.integration
    def test_yaml_config_integration(self, temp_dir, sample_config):
        """Test YAML configuration file integration."""
        config_file = os.path.join(temp_dir, 'test_config.yaml')
        
        # Write config to file
        with open(config_file, 'w') as f:
            yaml.dump(sample_config, f)
        
        # Read config back
        with open(config_file, 'r') as f:
            loaded_config = yaml.safe_load(f)
        
        # Verify configuration
        assert loaded_config == sample_config
        assert loaded_config['version'] == '1.0'
        assert loaded_config['bot']['name'] == 'test-bot'
    
    @pytest.mark.integration
    def test_directory_structure_integration(self, temp_dir):
        """Test directory structure creation and management."""
        # Create nested directory structure
        nested_path = os.path.join(temp_dir, 'level1', 'level2', 'level3')
        os.makedirs(nested_path, exist_ok=True)
        
        # Verify directories exist
        assert os.path.exists(nested_path)
        assert os.path.isdir(nested_path)
        
        # Create files at different levels
        files_to_create = [
            os.path.join(temp_dir, 'root_file.txt'),
            os.path.join(temp_dir, 'level1', 'level1_file.txt'),
            os.path.join(nested_path, 'level3_file.txt')
        ]
        
        for file_path in files_to_create:
            with open(file_path, 'w') as f:
                f.write(f"Content for {os.path.basename(file_path)}")
        
        # Verify all files exist
        for file_path in files_to_create:
            assert os.path.exists(file_path)
    
    @pytest.mark.integration
    @pytest.mark.slow
    def test_slow_integration_example(self):
        """Example of a slow integration test."""
        import time
        
        # Simulate a slow operation
        start_time = time.time()
        time.sleep(0.1)  # Sleep for 100ms
        end_time = time.time()
        
        duration = end_time - start_time
        assert duration >= 0.1
        assert duration < 1.0  # Should not take more than 1 second