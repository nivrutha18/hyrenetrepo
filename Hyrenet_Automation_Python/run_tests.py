#!/usr/bin/env python3
"""
Hyrenet Automation Framework - Python Version Runner
Installs dependencies and executes tests with reports
"""

import subprocess
import sys
import os
from pathlib import Path


def main():
    print("\n" + "="*80)
    print(" "*15 + "🧪 HYRENET AUTOMATION FRAMEWORK - PYTHON VERSION 🧪")
    print("="*80 + "\n")
    
    # Get framework directory
    framework_dir = Path(__file__).parent.absolute()
    os.chdir(framework_dir)
    
    print(f"📂 Framework Directory: {framework_dir}\n")
    
    # Step 1: Install dependencies
    print("📦 Step 1: Installing dependencies...")
    print("-" * 80)
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "-q"],
            check=True
        )
        print("✅ Dependencies installed successfully\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}\n")
        return 1
    
    # Step 2: Create directories
    print("📂 Step 2: Creating output directories...")
    print("-" * 80)
    os.makedirs("reports", exist_ok=True)
    os.makedirs("screenshots", exist_ok=True)
    os.makedirs("test-data", exist_ok=True)
    print("✅ Output directories created\n")
    
    # Step 3: Run tests
    print("🧪 Step 3: Running pytest tests...")
    print("-" * 80 + "\n")
    
    try:
        result = subprocess.run(
            [
                sys.executable, "-m", "pytest",
                "tests/",
                "-v",
                "--tb=short",
                "--html=reports/test-report.html",
                "--self-contained-html"
            ],
            cwd=framework_dir
        )
        
        print("\n" + "-" * 80)
        if result.returncode == 0:
            print("✅ All tests passed!\n")
        else:
            print(f"⚠️  Some tests failed (Exit code: {result.returncode})\n")
        
        # Step 4: Display report location
        print("📊 Step 4: Test Results")
        print("-" * 80)
        print(f"📁 Reports: {framework_dir}/reports/")
        print(f"📸 Screenshots: {framework_dir}/screenshots/")
        print(f"📝 Test output: {framework_dir}/test-output/\n")
        
        # Show report info
        report_file = framework_dir / "reports" / "test-report.html"
        if report_file.exists():
            print(f"✅ HTML Report generated: {report_file}\n")
            print(f"   Open it with: open {report_file}\n")
        
        print("="*80)
        print("✨ Test execution completed!")
        print("="*80 + "\n")
        
        return result.returncode
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Test execution failed: {e}\n")
        return 1
    except FileNotFoundError:
        print("❌ pytest not found. Please ensure pytest is installed.\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
