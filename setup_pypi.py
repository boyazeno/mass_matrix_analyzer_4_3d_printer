#!/usr/bin/env python3
"""
Setup script for packaging and uploading to PyPI
"""

import subprocess
import sys
from pathlib import Path

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed!")
        print(f"Error: {e.stderr}")
        return False

def setup_for_pypi():
    """Prepare and package for PyPI"""
    print("🚀 Setting up gcode-mass-matrix-analyzer for PyPI")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("pyproject.toml").exists():
        print("❌ pyproject.toml not found. Make sure you're in the project directory.")
        return False
    
    # Install build tools
    if not run_command(f"{sys.executable} -m pip install --upgrade build twine", "Installing build tools"):
        return False
    
    # Clean previous builds
    run_command("rm -rf dist/ build/ *.egg-info/", "Cleaning previous builds")
    
    # Build the package
    if not run_command(f"{sys.executable} -m build", "Building package"):
        return False
    
    # Check the package
    if not run_command(f"{sys.executable} -m twine check dist/*", "Checking package"):
        return False
    
    print("\n✅ Package built successfully!")
    print("\nNext steps:")
    print("1. Test upload to TestPyPI:")
    print(f"   {sys.executable} -m twine upload --repository testpypi dist/*")
    print("\n2. Upload to PyPI:")
    print(f"   {sys.executable} -m twine upload dist/*")
    print("\n3. Install from PyPI:")
    print("   pip install gcode-mass-matrix-analyzer")
    
    return True

def test_local_install():
    """Test local installation"""
    print("\n🧪 Testing local installation...")
    
    # Install in development mode
    if not run_command(f"{sys.executable} -m pip install -e .", "Installing in development mode"):
        return False
    
    # Test import
    try:
        import gcode_mass_matrix_analyzer
        print(f"✅ Package imported successfully (version: {gcode_mass_matrix_analyzer.__version__})")
        return True
    except ImportError as e:
        print(f"❌ Failed to import package: {e}")
        return False

if __name__ == "__main__":
    print("Choose an option:")
    print("1. Build package for PyPI")
    print("2. Test local installation")
    print("3. Both")
    
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    success = True
    
    if choice in ["1", "3"]:
        success &= setup_for_pypi()
    
    if choice in ["2", "3"]:
        success &= test_local_install()
    
    if success:
        print("\n🎉 All operations completed successfully!")
    else:
        print("\n💥 Some operations failed. Check the output above.")
        sys.exit(1)
