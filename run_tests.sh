#!/bin/bash
# run_tests.sh for AI Digital Twin Framework
# Usage: ./run_tests.sh

echo "--- 🧪 Running AI Digital Twin Test Suite ---"

# Set PYTHONPATH to include the current directory (linux style)
export PYTHONPATH=$PYTHONPATH:.

# Use the Windows Python executable which has the dependencies
# Bridging WSL2/Bash with the Windows environment
/mnt/c/Users/prodigal-son/anaconda3/python.exe -m pytest tests/test_api.py tests/test_core.py -v

if [ $? -eq 0 ]; then
    echo "--- ✅ All tests passed! ---"
else
    echo "--- ❌ Some tests failed. ---"
    exit 1
fi
 Aurora
