"""Application configuration."""

import os

# Server configuration
PORT = int(os.environ.get("PORT", 5000))
DEBUG = os.environ.get("DEBUG", "false").lower() == "true"

# Application metadata
VERSION = "1.0.0"
APP_NAME = "cache-layers-demo"
