#!/usr/bin/env python3
"""
Runner script for the enhanced backpropagation visualization
Usage: python run_backprop_gl.py
"""

import subprocess
import sys
import os

def run_manim_gl():
    """Run the backpropagation visualization with Manim GL"""
    
    # Ensure we're in the right directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Command to run with manim gl
    cmd = [
        "manim", 
        "backprop_gl_enhanced.py", 
        "BackpropGLVisualization",
        "--renderer=opengl",  # Use OpenGL renderer
        "--write_to_movie",   # Generate video output
        "-qh"                 # High quality
    ]
    
    print("Running Enhanced Backpropagation Visualization with Manim GL...")
    print("Command:", " ".join(cmd))
    print("-" * 50)
    
    try:
        # Run the command
        result = subprocess.run(cmd, check=True, capture_output=False)
        print("\n" + "="*50)
        print("✅ Visualization completed successfully!")
        print("Check your media/videos folder for the output file.")
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error running visualization: {e}")
        print("Make sure you have manim installed and configured properly.")
        return False
    except FileNotFoundError:
        print("\n❌ Manim not found. Please install manim first:")
        print("pip install manim")
        return False
    
    return True

def check_dependencies():
    """Check if required dependencies are available"""
    try:
        import numpy
        print("✅ NumPy is available")
    except ImportError:
        print("❌ NumPy not found. Install with: pip install numpy")
        return False
    
    # Check if manim is available
    try:
        result = subprocess.run(["manim", "--version"], 
                              capture_output=True, text=True, check=True)
        print(f"✅ Manim is available: {result.stdout.strip()}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Manim not found. Install with: pip install manim")
        return False
    
    return True

if __name__ == "__main__":
    print("Enhanced Backpropagation Visualization Runner")
    print("="*50)
    
    # Check dependencies first
    if not check_dependencies():
        print("\n❌ Missing dependencies. Please install them and try again.")
        sys.exit(1)
    
    # Run the visualization
    success = run_manim_gl()
    
    if success:
        print("\n🎉 All done! Your backpropagation visualization is ready.")
    else:
        print("\n❌ Something went wrong. Check the error messages above.")
        sys.exit(1) 