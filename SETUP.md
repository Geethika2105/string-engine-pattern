"""
Installation and Setup Guide for String Pattern Matching Engine

This file provides step-by-step instructions for setting up the project.
"""

# ============================================================================
# QUICK START GUIDE
# ============================================================================

"""
OPTION 1: Quick Start (Recommended)
====================================

1. Open Command Prompt/Terminal
2. Navigate to project folder:
   cd path/to/string\ pattern\ engine

3. Install dependencies:
   pip install -r requirements.txt

4. Run the application:
   python main.py

DONE! The GUI should launch.
"""

# ============================================================================
# DETAILED INSTALLATION STEPS
# ============================================================================

"""
STEP 1: Check Python Installation
==================================

Open Command Prompt/Terminal and run:
    python --version

Required: Python 3.7 or higher
If not installed, download from: https://www.python.org/downloads/

Note for Windows: 
- Add Python to PATH during installation
- Or use "py" command instead of "python"
"""

"""
STEP 2: Navigate to Project Directory
======================================

Windows:
    cd C:\\Users\\YourUsername\\Desktop\\string pattern engine

Linux/Mac:
    cd ~/Desktop/string_pattern_engine
    (or wherever you extracted it)
"""

"""
STEP 3: Install Required Packages
==================================

Method A (Recommended):
    pip install -r requirements.txt

Method B (Manual):
    pip install matplotlib>=3.5.0

This installs:
- matplotlib: For creating performance charts
- tkinter: Pre-installed with Python
"""

"""
STEP 4: Verify Installation
============================

Test if matplotlib is installed correctly:
    python -c "import matplotlib; print('Matplotlib OK')"

Expected output:
    Matplotlib OK

If error, try:
    pip install --upgrade matplotlib
"""

"""
STEP 5: Run the Application
============================

Execute:
    python main.py

The GUI window should appear within 2-3 seconds.

If you see the window, installation is successful!
"""

# ============================================================================
# TROUBLESHOOTING
# ============================================================================

"""
PROBLEM: "ModuleNotFoundError: No module named 'matplotlib'"
SOLUTION:
    1. pip install --upgrade pip
    2. pip install matplotlib>=3.5.0
    3. Restart terminal and try again


PROBLEM: "python: command not found" (Linux/Mac)
SOLUTION:
    Use: python3 main.py
    OR add alias: alias python=python3


PROBLEM: "python: command not found" (Windows)
SOLUTION:
    1. Reinstall Python with "Add to PATH" checked
    2. Use: py main.py
    3. Add Python to PATH manually


PROBLEM: GUI doesn't open or crashes
SOLUTION:
    1. Check Python version: python --version
    2. Run from terminal (not directly): python main.py
    3. Check for error messages in terminal
    4. Ensure all files are in correct directories


PROBLEM: Chart not displaying in GUI
SOLUTION:
    1. Reinstall matplotlib: pip install --upgrade matplotlib
    2. Restart the application
    3. Try on a different machine
"""

# ============================================================================
# SYSTEM REQUIREMENTS
# ============================================================================

"""
Minimum Requirements:
    - CPU: Any modern processor
    - RAM: 2GB minimum, 4GB recommended
    - Disk Space: 50MB
    - Screen Resolution: 1024x768 minimum, 1400x800 recommended

Operating System:
    - Windows 10/11
    - Linux (Ubuntu, Debian, etc.)
    - macOS 10.14+
"""

# ============================================================================
# PROJECT FILE STRUCTURE
# ============================================================================

"""
Correct Project Structure:

stringpatternengine/
├── main.py                          ← START HERE
├── gui.py                           ← Main interface
├── README.md                        ← Full documentation
├── SETUP.py                         ← This file
├── requirements.txt                 ← Dependencies
├── algorithms/
│   ├── __init__.py
│   ├── naive.py
│   ├── kmp.py
│   ├── rabinkarp.py
│   └── boyermoore.py
├── utils/
│   ├── __init__.py
│   ├── filehandler.py
│   ├── timer.py
│   └── visualizer.py
├── assets/                          ← (Empty, for future use)
└── reports/                         ← (Empty, for generated files)

If this structure is wrong, download again.
"""

# ============================================================================
# RUNNING THE APPLICATION
# ============================================================================

"""
NORMAL EXECUTION:
    python main.py

Then in the GUI:
    1. Enter text or load a .txt file
    2. Enter pattern to search
    3. Select algorithm
    4. Click Search

COMPARE ALL ALGORITHMS:
    1. Enter text and pattern
    2. Click "Compare All" button
    3. View performance chart

EXPORT RESULTS:
    1. Perform a search
    2. Menu → File → Export Results
    3. Choose save location
"""

# ============================================================================
# USEFUL COMMANDS
# ============================================================================

"""
List installed packages:
    pip list

Check specific package:
    pip show matplotlib

Upgrade pip:
    pip install --upgrade pip

Create test .txt file for testing:
    (Create a file named test.txt with sample text)

Check Python path:
    python -c "import sys; print(sys.path)"
"""

# ============================================================================
# SUPPORT & REFERENCES
# ============================================================================

"""
Official Documentation:
    - Python: https://docs.python.org/3/
    - Tkinter: https://tkdocs.com/
    - Matplotlib: https://matplotlib.org/

If you encounter issues:
    1. Read the error message carefully
    2. Check troubleshooting section above
    3. Verify file structure
    4. Try on another computer (if possible)
    5. Reinstall Python from scratch

For B.Tech submission:
    - Include this file in documentation
    - Include requirements.txt
    - Ensure all code files are present
    - Test on lab machine before submission
    - Keep backup copy
"""

# ============================================================================
# FIRST RUN CHECKLIST
# ============================================================================

"""
Before first run, verify:

☐ Python 3.7+ installed
☐ pip available in terminal
☐ All project files present
☐ In correct directory
☐ Matplotlib installed
☐ No antivirus blocking Python
☐ Sufficient disk space
☐ Terminal shows no errors

After first run:
☐ GUI window opens
☐ Can enter text
☐ Can select algorithm
☐ Search button works
☐ Results display correctly
☐ Charts appear
☐ No crashes or errors

Ready for submission!
"""
