"""Utility functions for the application."""

from config import VERSION


def format_response(status: str, version: str) -> dict:
    """Format a standard API response.

    Args:
        status: The current application status.
        version: The application version string.

    Returns:
        A dictionary with status and version fields.
    """
    return {
        "status": status,
        "version": version,
    }


def get_version() -> str:
    """Return the current application version.

    Returns:
        The version string from config.
    """
    return VERSION
