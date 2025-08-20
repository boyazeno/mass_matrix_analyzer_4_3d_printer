#!/usr/bin/env python3
"""
Test script for zipped G-code functionality
"""

import zipfile
import tempfile
import shutil
from pathlib import Path
from gcode_mass_matrix_analyzer import analyze_gcode_zip, print_zip_analysis_results

def create_test_zip():
    """Create a test zip file for testing"""
    # Create a temporary directory structure
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        
        # Create Metadata directory
        metadata_dir = temp_path / "Metadata"
        metadata_dir.mkdir()
        
        # Copy the example.gcode to the metadata directory
        source_gcode = Path("example.gcode")
        if source_gcode.exists():
            dest_gcode = metadata_dir / "test_print.gcode"
            shutil.copy2(source_gcode, dest_gcode)
            
            # Create the zip file
            zip_path = Path("test_example.gcode.zip")
            with zipfile.ZipFile(zip_path, 'w') as zip_ref:
                for file_path in temp_path.rglob("*"):
                    if file_path.is_file():
                        arcname = file_path.relative_to(temp_path)
                        zip_ref.write(file_path, arcname)
            
            print(f"Created test zip file: {zip_path}")
            return zip_path
        else:
            print("example.gcode not found - cannot create test zip")
            return None

def test_zip_functionality():
    """Test the zip functionality"""
    print("Testing Zipped G-code Functionality")
    print("=" * 50)
    
    # Create test zip if needed
    test_zip = create_test_zip()
    if not test_zip:
        return False
    
    try:
        # Test the zip analysis
        print(f"\nTesting zip analysis with min_arc_angle=0.05...")
        mass_matrix, stats = print_zip_analysis_results(str(test_zip), min_arc_angle=0.05)
        
        if mass_matrix is not None and stats is not None:
            print("\n✅ Zip analysis completed successfully!")
            print(f"Source: {stats.get('source_zip', 'Unknown')}")
            print(f"G-code file: {stats.get('gcode_file', 'Unknown')}")
            return True
        else:
            print("\n❌ Zip analysis failed!")
            return False
            
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # Clean up test zip
        if test_zip and test_zip.exists():
            test_zip.unlink()
            print(f"\nCleaned up test file: {test_zip}")

if __name__ == "__main__":
    success = test_zip_functionality()
    exit(0 if success else 1)
