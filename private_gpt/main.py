"""Main entry point for the application."""

import logging

from private_gpt.di import global_injector
from private_gpt.launcher import create_app

logging.basicConfig(level=logging.INFO)

# Create the FastAPI app
app = create_app(global_injector)
