"""Infrastructure validation tests."""

import pytest
import sys
from pathlib import Path


class TestInfrastructure:
    """Test the testing infrastructure setup."""

    def test_python_version(self):
        """Test that Python version is supported."""
        assert sys.version_info >= (3, 8), "Python 3.8+ required"

    def test_project_structure(self):
        """Test that project structure exists."""
        project_root = Path(__file__).parent.parent
        
        # Check main package exists
        assert (project_root / "phdseeker").exists()
        assert (project_root / "phdseeker" / "__init__.py").exists()
        
        # Check configuration files
        assert (project_root / "pyproject.toml").exists()
        
        # Check test structure
        assert (project_root / "tests").exists()
        assert (project_root / "tests" / "__init__.py").exists()
        assert (project_root / "tests" / "conftest.py").exists()

    def test_dependencies_importable(self):
        """Test that core dependencies can be imported."""
        import pandas
        import yaml
        import rich
        import httpx
        import bs4
        import openpyxl
        
        # Test versions are reasonable
        assert hasattr(pandas, '__version__')
        # Rich uses __version__ in some versions, but not all
        # Just verify the module imported successfully

    def test_fixtures_available(self, temp_dir, sample_config, sample_dataframe):
        """Test that shared fixtures work correctly."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test sample_config fixture
        assert isinstance(sample_config, dict)
        assert 'universities' in sample_config
        
        # Test sample_dataframe fixture
        assert not sample_dataframe.empty
        assert 'title' in sample_dataframe.columns

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker works."""
        assert True

    @pytest.mark.integration  
    def test_integration_marker(self):
        """Test that integration marker works."""
        assert True

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker works."""
        assert True

    def test_mock_fixtures(self, mock_http_response, mock_httpx_client):
        """Test that mock fixtures work correctly."""
        assert mock_http_response.status_code == 200
        assert mock_httpx_client.get.return_value.status_code == 200

    def test_file_fixtures(self, sample_yaml_file, temp_dir):
        """Test that file fixtures work correctly."""
        assert sample_yaml_file.exists()
        assert sample_yaml_file.suffix == '.yaml'
        
        # Test file is in temp directory
        assert sample_yaml_file.parent == temp_dir