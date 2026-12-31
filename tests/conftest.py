import custom_components  # noqa: F401  (this repository, before the test folder of the plugin)
import pytest


@pytest.fixture(autouse=True)
def _custom(enable_custom_integrations):
    yield
