# Manim projects

Python animation scripts for neural networks, physics, mathematics, and political science coursework. The scripts import `manimlib` and use ManimGL. The saved renders below can be viewed without installing it.

## Animation preview

![Excerpt from the committed backpropagation animation](docs/demo/backpropagation.gif)

This seven-second GIF comes from the existing [BackpropagationDemo.mp4](media/videos/BackpropagationDemo.mp4), starting at six seconds. The scene source is [backprop.py](backprop.py).

## Watch the saved renders

| Animation | Video | Source |
| --- | --- | --- |
| Backpropagation | [MP4](media/videos/BackpropagationDemo.mp4) | [backprop.py](backprop.py) |
| Black box | [MP4](media/videos/BlackBoxAnimation.mp4) | [black_box.py](black_box.py) |
| Satisfaction graph | [MP4](media/videos/SatisfactionGraph.mp4) | [satisfaction.py](satisfaction.py) |
| Technology literacy regression | [MP4](media/videos/TechLiteracyRegression.mp4) | [regres1.py](regres1.py) |

The saved renders let you inspect the work without installing Manim. They are historical outputs and may not match every later edit to the source scripts.

## Render a scene

Use a new virtual environment instead of the committed `manim_env_311` folder, which contains machine-specific binaries.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install manimgl numpy scipy
manimgl backprop.py BackpropagationDemo -w
```

ManimGL needs its graphics and text-rendering dependencies. Scenes that use LaTeX also need a TeX installation. `custom_config.yml` contains the local rendering settings; review its paths before rendering on another machine.

Manim Community uses a different API. Installing its `manim` package alone will not satisfy these scripts' `manimlib` imports.

## Recreate the GIF

```sh
ffmpeg -ss 6 -i media/videos/BackpropagationDemo.mp4 -t 7 \
  -vf 'fps=12,scale=800:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse' \
  docs/demo/backpropagation.gif
```

The GIF uses 12 frames per second at 800 pixels wide. The MP4 link above retains the full saved animation.
