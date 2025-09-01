"""Shared pytest fixtures for testing phdseeker."""

import tempfile
import shutil
from pathlib import Path
from typing import Dict, Any
from unittest.mock import MagicMock

import pytest
import pandas as pd
import yaml


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def sample_config():
    """Provide sample configuration data."""
    return {
        'universities': {
            'test_university': {
                'name': 'Test University',
                'url': 'https://test-university.edu',
                'enabled': True
            }
        },
        'search_params': {
            'keywords': ['PhD', 'doctorate', 'research'],
            'fields': ['Computer Science', 'Engineering']
        }
    }


@pytest.fixture
def sample_yaml_file(temp_dir, sample_config):
    """Create a sample YAML configuration file."""
    yaml_file = temp_dir / 'test_config.yaml'
    with open(yaml_file, 'w') as f:
        yaml.dump(sample_config, f)
    return yaml_file


@pytest.fixture
def sample_dataframe():
    """Provide sample pandas DataFrame for testing."""
    data = {
        'title': ['PhD Position 1', 'PhD Position 2', 'Research Position'],
        'university': ['University A', 'University B', 'Institute C'],
        'location': ['City A', 'City B', 'City C'],
        'url': ['http://example1.com', 'http://example2.com', 'http://example3.com'],
        'deadline': ['2024-12-31', '2024-11-30', '2024-10-31'],
        'field': ['Computer Science', 'Biology', 'Physics']
    }
    return pd.DataFrame(data)


@pytest.fixture
def mock_http_response():
    """Mock HTTP response object."""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.text = '<html><body><h1>Test Page</h1></body></html>'
    mock_response.headers = {'Content-Type': 'text/html'}
    return mock_response


@pytest.fixture
def mock_httpx_client():
    """Mock httpx client for HTTP requests."""
    mock_client = MagicMock()
    mock_client.get.return_value.status_code = 200
    mock_client.get.return_value.text = '<html><body>Test</body></html>'
    return mock_client


@pytest.fixture
def sample_html_content():
    """Provide sample HTML content for parsing tests."""
    return """
    <html>
        <head><title>PhD Positions</title></head>
        <body>
            <div class="position">
                <h2>PhD in Computer Science</h2>
                <p class="university">Test University</p>
                <p class="location">Test City</p>
                <a href="/apply/123">Apply Now</a>
                <span class="deadline">Deadline: 2024-12-31</span>
            </div>
            <div class="position">
                <h2>Research Position in AI</h2>
                <p class="university">Another University</p>
                <p class="location">Another City</p>
                <a href="/apply/456">Apply Now</a>
                <span class="deadline">Deadline: 2024-11-30</span>
            </div>
        </body>
    </html>
    """


@pytest.fixture
def mock_beautiful_soup(sample_html_content):
    """Mock BeautifulSoup object with sample content."""
    from bs4 import BeautifulSoup
    return BeautifulSoup(sample_html_content, 'html.parser')


@pytest.fixture
def sample_xlsx_file(temp_dir, sample_dataframe):
    """Create a sample Excel file for testing."""
    xlsx_file = temp_dir / 'test_output.xlsx'
    sample_dataframe.to_excel(xlsx_file, index=False)
    return xlsx_file


@pytest.fixture
def mock_console():
    """Mock rich console for output testing."""
    from unittest.mock import MagicMock
    mock_console = MagicMock()
    return mock_console


@pytest.fixture
def environment_variables():
    """Provide sample environment variables."""
    return {
        'PHDSEEKER_CONFIG': '/tmp/test_config.yaml',
        'PHDSEEKER_OUTPUT_DIR': '/tmp/output',
        'PHDSEEKER_LOG_LEVEL': 'DEBUG'
    }


@pytest.fixture
def mock_file_system(temp_dir):
    """Mock file system operations."""
    class MockFileSystem:
        def __init__(self, base_dir):
            self.base_dir = base_dir
            
        def create_file(self, path, content=''):
            file_path = self.base_dir / path
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_text(content)
            return file_path
            
        def create_dir(self, path):
            dir_path = self.base_dir / path
            dir_path.mkdir(parents=True, exist_ok=True)
            return dir_path
    
    return MockFileSystem(temp_dir)


@pytest.fixture
def cli_args():
    """Provide sample CLI arguments."""
    return {
        'search': True,
        'output': 'test_results.xlsx',
        'config': 'config.yaml',
        'verbose': True,
        'fields': ['Computer Science'],
        'keywords': ['PhD', 'research']
    }


@pytest.fixture(autouse=True)
def reset_caches():
    """Reset any module-level caches before each test."""
    # This fixture runs automatically before each test
    # Add any cache clearing logic here if needed
    yield
    # Cleanup after test if needed