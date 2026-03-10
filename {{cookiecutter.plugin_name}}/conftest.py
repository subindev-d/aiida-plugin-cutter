"""pytest fixtures for simplified testing."""

import pytest

pytest_plugins = ["aiida.tools.pytest_fixtures"]


@pytest.fixture(scope="function", autouse=True)
def clear_database_auto(aiida_profile_clean):
    """Automatically clear database in between tests."""


@pytest.fixture(scope="function")
def {{cookiecutter.entry_point_prefix}}_code(aiida_computer_local, aiida_code_installed):
    """Get a {{cookiecutter.entry_point_prefix}} code."""
    return aiida_code_installed(
        computer=aiida_computer_local(),
        filepath_executable="diff",
        default_calc_job_plugin="{{cookiecutter.entry_point_prefix}}",
    )
