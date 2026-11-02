#!/usr/bin/env python3
"""
Main test runner for backpropagation visualization with manimlib
Usage: python3 maintest.py
"""

import subprocess
import sys
import os
from pathlib import Path

def run_backprop_visualization():
    """Run the backpropagation visualization using manimlib"""
    
    # Get the current directory
    current_dir = Path(__file__).parent.absolute()
    
    # Check for virtual environments in order of preference
    venv_candidates = [
        current_dir / "manim_env_311",
        current_dir / "manim_env"
    ]
    
    venv_path = None
    manimgl_path = None
    
    for candidate in venv_candidates:
        if candidate.exists():
            potential_manimgl = candidate / "bin" / "manimgl"
            if potential_manimgl.exists():
                venv_path = candidate
                manimgl_path = potential_manimgl
                break
    
    if not venv_path:
        print("❌ No manim virtual environment found!")
        print("Please create one with: python3 -m venv manim_env_311")
        print("Then install manimgl: pip install manimgl")
        return False
    
    print(f"✅ Using virtual environment: {venv_path}")
    print(f"✅ Using manimgl: {manimgl_path}")
    
    # Available scene options
    scenes = {
        "1": ("backprop.py", "BackpropagationDemo"),
        "2": ("backprop3D.py", "BackpropagationDemo3D"), 
        "3": ("backprop_gl_enhanced.py", "BackpropGLVisualization"),
        "4": ("neural_network_animation.py", "NeuralNetworkAnimation")
    }
    
    print("\n🧠 BACKPROPAGATION VISUALIZATION RUNNER")
    print("=" * 50)
    print("Available visualizations:")
    print("1. Standard Backpropagation Demo")
    print("2. 3D Backpropagation Demo") 
    print("3. Enhanced GL Visualization (RECOMMENDED)")
    print("4. Neural Network Animation")
    print()
    
    choice = input("Select visualization (1-4) or press Enter for default [3]: ").strip()
    if not choice:
        choice = "3"
    
    if choice not in scenes:
        print("❌ Invalid choice. Using default (3).")
        choice = "3"
    
    script_file, scene_class = scenes[choice]
    
    # Check if the script file exists
    script_path = current_dir / script_file
    if not script_path.exists():
        print(f"❌ Script file not found: {script_path}")
        return False
    
    print(f"🚀 Running: {scene_class} from {script_file}")
    print("-" * 50)
    
    # Quality options
    quality_options = {
        "l": "-ql",  # Low quality (fastest)
        "m": "-qm",  # Medium quality
        "h": "-qh",  # High quality
        "k": "-qk"   # 4K quality (slowest)
    }
    
    quality = input("Choose quality (l/m/h/k) or press Enter for high [h]: ").strip().lower()
    if quality not in quality_options:
        quality = "h"
    
    quality_flag = quality_options[quality]
    
    # Command to run manimgl
    cmd = [
        str(manimgl_path),
        str(script_path),
        scene_class,
        quality_flag,
        "--write_to_movie"
    ]
    
    print(f"Quality: {quality_flag}")
    print("Command:", " ".join(cmd))
    print()
    
    try:
        # Change to the project directory
        os.chdir(current_dir)
        
        # Run the command
        print("▶️  Starting manimlib visualization...")
        print("This may take a few minutes depending on quality and complexity...")
        print()
        
        result = subprocess.run(cmd, check=False)
        
        if result.returncode == 0:
            print()
            print("✅ Visualization completed successfully!")
            print("📁 Check your media/videos folder for the output.")
            
            # Try to find the generated video
            media_dir = current_dir / "media" / "videos"
            if media_dir.exists():
                video_files = list(media_dir.rglob("*.mp4"))
                if video_files:
                    latest_video = max(video_files, key=lambda x: x.stat().st_mtime)
                    print(f"📹 Latest video: {latest_video}")
        else:
            print(f"\n❌ Process exited with code {result.returncode}")
            if result.returncode == 1:
                print("💡 This might be due to:")
                print("   - Syntax error in the Python file")
                print("   - Missing dependencies")
                print("   - File path issues")
                print("\n🔧 Try running with a simpler scene first:")
                print(f"   {manimgl_path} {current_dir}/backprop.py BackpropagationDemo -ql")
            return False
            
    except KeyboardInterrupt:
        print("\n🛑 Interrupted by user")
        return False
    except Exception as e:
        print(f"\n❌ Error running visualization: {e}")
        return False
    
    return True

def quick_test():
    """Run a quick syntax test of the files"""
    current_dir = Path(__file__).parent.absolute()
    
    test_files = [
        "backprop.py",
        "backprop3D.py", 
        "backprop_gl_enhanced.py",
        "neural_network_animation.py"
    ]
    
    print("🔍 Running syntax check on visualization files...")
    
    for file_name in test_files:
        file_path = current_dir / file_name
        if file_path.exists():
            try:
                # Try to compile the file
                with open(file_path, 'r') as f:
                    compile(f.read(), file_path, 'exec')
                print(f"✅ {file_name}: Syntax OK")
            except SyntaxError as e:
                print(f"❌ {file_name}: Syntax Error - {e}")
                return False
            except Exception as e:
                print(f"⚠️  {file_name}: Warning - {e}")
        else:
            print(f"❌ {file_name}: File not found")
    
    return True

def check_environment():
    """Check the environment and dependencies"""
    print("🔍 Checking environment...")
    
    # Check Python version
    python_version = sys.version_info
    print(f"🐍 Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version < (3, 7):
        print("❌ Python 3.7+ required for ManimGL")
        return False
    
    # Check for numpy
    try:
        import numpy as np
        print(f"✅ NumPy {np.__version__} is available")
    except ImportError:
        print("❌ NumPy not found. Install with: pip install numpy")
        return False
    
    return True

def show_help():
    """Show usage instructions"""
    print("""
🎯 MANIMLIB BACKPROPAGATION VISUALIZATION RUNNER

This script runs neural network backpropagation visualizations using ManimGL.

FEATURES:
🧠 Multiple visualization types (standard, 3D, enhanced)
🎬 Quality options (low to 4K)
🔍 Automatic environment detection
✅ Syntax checking
📁 Auto-finds generated videos

REQUIREMENTS:
- Python 3.7+
- Virtual environment with manimgl installed
- NumPy

QUICK SETUP:
1. Create virtual environment: python3 -m venv manim_env_311
2. Activate it: source manim_env_311/bin/activate  
3. Install manimgl: pip install manimgl
4. Run this script: python3 maintest.py

AVAILABLE VISUALIZATIONS:
1. Standard Backpropagation Demo - Classic backprop with weight updates
2. 3D Backpropagation Demo - Same as above but with 3D camera movements
3. Enhanced GL Visualization - Detailed mathematical visualization (RECOMMENDED)
4. Neural Network Animation - Forward pass animation with equations

USAGE:
python3 maintest.py              # Interactive mode
python3 maintest.py --test       # Syntax check only
python3 maintest.py --help       # Show this help

The script will automatically:
- Find your virtual environment
- Check file syntax
- Run the selected visualization
- Show you where the output video is saved

TROUBLESHOOTING:
- If you get import errors, make sure manimgl is installed in your venv
- If you get 'NoneType' errors, check file paths and syntax
- For performance issues, try lower quality settings first
""")

if __name__ == "__main__":
    print("🧠 NEURAL NETWORK BACKPROPAGATION VISUALIZER")
    print("=" * 55)
    
    # Handle command line arguments
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ["-h", "--help", "help"]:
            show_help()
            sys.exit(0)
        elif arg in ["-t", "--test", "test"]:
            print("Running syntax test only...")
            success = check_environment() and quick_test()
            if success:
                print("\n✅ All tests passed!")
            else:
                print("\n❌ Tests failed. Check errors above.")
            sys.exit(0 if success else 1)
    
    # Check environment
    if not check_environment():
        print("\n❌ Environment check failed.")
        print("Run 'python3 maintest.py --help' for setup instructions.")
        sys.exit(1)
    
    # Run syntax test
    if not quick_test():
        print("\n❌ Syntax check failed. Fix errors before running.")
        sys.exit(1)
    
    print()
    
    # Run the visualization
    success = run_backprop_visualization()
    
    if success:
        print("\n🎉 All done! Your neural network visualization is ready.")
        print("💡 Pro tip: Try different quality settings and visualization types!")
    else:
        print("\n❌ Something went wrong. Check the error messages above.")
        print("💡 Try: python3 maintest.py --test")
        print("💡 Or:  python3 maintest.py --help")
        sys.exit(1)
