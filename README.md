# Manim Projects Collection

A comprehensive collection of mathematical animations and visualizations created using [Manim](https://www.manim.community/), a Python library for creating mathematical animations.

This repository contains various animation projects covering topics in:
- **Neural Networks & Machine Learning** (Backpropagation, Neural Network Visualization)
- **Physics Simulations** (3-Body Problem, Harmonic Oscillators, Lorenz Attractor)
- **Mathematical Visualizations** (Prime Sets, QR Codes, Regression Analysis)
- **Educational Content** (Communication Theory, Risk Analysis)
- **Interactive Visualizations** (Tetris, Maze Generation)

### Prerequisites

- Python 3.11+ (recommended)
- Manim Community Edition
- Required dependencies (see Installation section)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/cadeKukk/manim_projects.git
   cd manim_projects
   ```

2. **Set up virtual environment:**
   ```bash
   python -m venv manim_env_311
   source manim_env_311/bin/activate  # On Windows: manim_env_311\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install manim
   pip install numpy matplotlib scipy
   ```

### Basic Usage

To render any animation, use the following command structure:
```bash
manim -pql filename.py ClassName
```

For high quality output:
```bash
manim -pqh filename.py ClassName
```

## 📁 Project Structure

```
manim_projects/
├── README.md
├── custom_config.yml          # Custom Manim configuration
├── qr_code.png               # QR code asset
│
├── 🧠 Machine Learning & AI
│   ├── backprop.py           # Backpropagation visualization
│   ├── backprop3D.py         # 3D backpropagation animation
│   ├── neural_network_animation.py  # Neural network structure
│   ├── network.py            # Network topology visualization
│   └── NurNet.py             # Nursing network analysis
│
├── 🔬 Physics & Simulations
│   ├── 3body.py              # Three-body problem simulation
│   ├── HO_HA.py              # Harmonic oscillator analysis
│   ├── lorenz.py             # Lorenz attractor visualization
│   └── tetris.py             # Tetris game simulation
│
├── 📊 Data Visualization & Analysis
│   ├── fruit_viz.py          # Fruit data visualization
│   ├── regres1.py            # Regression analysis
│   ├── risk_matrix.py        # Risk assessment matrix
│   └── satisfaction.py       # Satisfaction survey analysis
│
├── 📚 Educational Content
│   ├── COMM201.py            # Communication theory
│   ├── anotherComm.py        # Additional communication concepts
│   ├── commReason.py         # Communication reasoning
│   ├── black_box.py          # Black box analysis
│   └── safety.py             # Safety analysis
│
├── 🎮 Interactive & Games
│   ├── maze.py               # Maze generation and solving
│   ├── tetrisnur.py          # Tetris nursing application
│   └── pet.py                # Pet-related visualization
│
├── 🔢 Mathematical Concepts
│   ├── primeset.py           # Prime number sets
│   ├── QR_Test.py            # QR code generation/analysis
│   ├── dimbi.py              # Dimensional analysis
│   └── setout.py             # Set theory operations
│
├── 🏛️ Social & Policy Analysis
│   ├── police1.py            # Police data analysis
│   ├── techno_US.py          # Technology trends in US
│   └── imagenur.py           # Image nursing analysis
│
└── 📁 Output Directories
    ├── media/                # Generated videos and images
    └── videos-master/        # Master video collection
```

## 🎬 Featured Animations

### Neural Network Backpropagation
```bash
manim -pql backprop.py BackpropagationScene
```
Visualizes the backpropagation algorithm in neural networks with gradient flow animations.

### Three-Body Problem
```bash
manim -pql 3body.py ThreeBodyProblem
```
Simulates the chaotic motion of three celestial bodies under gravitational forces.

### Lorenz Attractor
```bash
manim -pql lorenz.py LorenzAttractor
```
Creates the famous butterfly-shaped strange attractor from chaos theory.

### Prime Number Visualization
```bash
manim -pql primeset.py PrimeSetVisualization
```
Explores patterns and properties of prime numbers through visual representation.

## ⚙️ Configuration

The repository includes a `custom_config.yml` file for personalized Manim settings. Key configurations:
- Output quality settings
- Custom color schemes
- Animation timing preferences
- Export formats

## 🎨 Animation Categories

### 🔬 **Scientific Visualizations**
- Complex mathematical concepts made accessible
- Physics simulations with real-time parameter adjustment
- Data-driven animations for research presentation

### 📊 **Educational Content**
- Step-by-step mathematical proofs
- Interactive learning modules
- Concept explanation animations

### 🎮 **Interactive Demonstrations**
- Algorithm visualizations
- Game theory applications
- Problem-solving animations

## 🛠️ Development

### Adding New Animations

1. Create a new Python file in the appropriate category folder
2. Import necessary Manim classes:
   ```python
   from manim import *
   ```
3. Define your scene class:
   ```python
   class YourScene(Scene):
       def construct(self):
           # Your animation code here
           pass
   ```

### Best Practices

- Use descriptive class and method names
- Comment complex mathematical operations
- Optimize animations for both clarity and performance
- Test with different quality settings

## 📋 Requirements

### Core Dependencies
- `manim` - Main animation library
- `numpy` - Numerical computations
- `matplotlib` - Additional plotting capabilities
- `scipy` - Scientific computing tools

### Optional Dependencies
- `pillow` - Image processing
- `opencv-python` - Computer vision operations
- `pandas` - Data manipulation (for data visualization projects)

## 🤝 Contributing

Contributions are welcome! Please feel free to:
1. Fork the repository
2. Create a feature branch
3. Add your animation or improvement
4. Submit a pull request

### Contribution Guidelines
- Follow PEP 8 style guidelines
- Include documentation for new animations
- Test animations at multiple quality settings
- Provide example usage commands

## 📄 License

This project is open source. Please check individual file headers for specific licensing information.

## 🙋‍♂️ Support

For questions, suggestions, or issues:
- Open an issue on GitHub
- Check the [Manim Community Documentation](https://docs.manim.community/)
- Visit the [Manim Discord Server](https://discord.gg/mMRrZQW)

## 🎓 Learning Resources

- [Manim Community Edition Docs](https://docs.manim.community/)
- [3Blue1Brown's Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
- [Manim Tutorial Series](https://www.youtube.com/results?search_query=manim+tutorial)

---

**Happy Animating!** 🎬✨

*Created with ❤️ using Manim Community Edition* 
