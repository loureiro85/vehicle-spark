import pytest
from pyspark.sql import SparkSession

def pytest_addoption(parser):
    parser.addoption(
        "--full-data", action="store_true", default=False, help="Run tests against full dataset instead of samples"
    )

@pytest.fixture(scope="session")
def spark():
    """Provides a shared SparkSession for tests."""
    spark_session = (SparkSession.builder
        .appName("VED Data Pipeline Tests")
        .config("spark.sql.legacy.timeParserPolicy", "LEGACY")
        .getOrCreate())
    yield spark_session
    spark_session.stop()

@pytest.fixture
def use_full_data(request):
    """Returns whether to use the full data for testing."""
    return request.config.getoption("--full-data")
