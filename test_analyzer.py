#!/usr/bin/env python3
"""
Test script for the G-code Mass Matrix Analyzer
"""

import math
from gcode_mass_matrix_analyzer import GCodeMassMatrixAnalyzer, print_mass_matrix

def test_analyzer():
    """Test the analyzer with the example G-code file"""
    gcode_file = "example.gcode"
    min_arc_angle = 0.05  # 0.05 radians ≈ 2.9 degrees
    
    print("Testing G-code Mass Matrix Analyzer")
    print("=" * 50)
    print(f"Using min_arc_angle: {min_arc_angle:.3f} rad ({math.degrees(min_arc_angle):.1f}°)")
    
    try:
        analyzer = GCodeMassMatrixAnalyzer(gcode_file, min_arc_angle=min_arc_angle)
        mass_matrix, stats = analyzer.analyze()
        print_mass_matrix(mass_matrix, stats)
        
        print("\nTest completed successfully!")
        return True
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_analyzer()
