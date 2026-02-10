import os
import sys
import subprocess
from pathlib import Path

def run_cmd(cmd):
    print(f"Running: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

def main():
    print("--- 🚀 AI Digital Twin: Pristine Setup ---")
    
    # 1. Check Python version
    if sys.version_info < (3, 11):
        print("❌ Error: Python 3.11 or higher is required.")
        sys.exit(1)

    # 2. Install core dependencies
    print("📦 Installing dependencies via Poetry...")
    try:
        run_cmd("poetry install")
    except:
        print("Falling back to pip...")
        run_cmd("pip install .")

    # 3. Initialize project structure
    print("🏗️ Initializing project structure...")
    run_cmd("ai-twin init .")

    # 4. Generate Docker Compose
    print("🐳 Generating Docker environment...")
    run_cmd("ai-twin deploy docker-compose")

    print("\n--- ✅ Setup Complete! ---")
    print("Next steps:")
    print("1. Set your API keys in .env")
    print("2. Run 'docker-compose up -d'")
    print("3. Add your first agent: 'ai-twin create-agent my-twin'")
    print("4. Ingest data: 'ai-twin ingest https://docs.example.com'")

if __name__ == "__main__":
    main()
