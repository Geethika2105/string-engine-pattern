"""
String Pattern Matching Engine - Main Entry Point

This is the main entry point for the application.
Run this file to start the GUI application.

Usage:
    python main.py

Project: Efficient String Pattern Matching Engine Using Multiple Algorithms
Version: 1.0
Author: Academic Project
"""

import sys
import os
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from gui import main as start_gui


if __name__ == "__main__":
    """Entry point for the application."""
    try:
        # Start the GUI application
        start_gui()
    except ImportError as e:
        print(f"Error: Missing required module - {e}")
        print("\nPlease install required packages:")
        print("pip install matplotlib")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)
