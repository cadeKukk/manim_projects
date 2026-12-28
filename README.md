# Manim projects

Python animation scripts for neural networks, physics, mathematics, and political science coursework. The scripts import `manimlib` and use [ManimGL](https://github.com/3b1b/manim). The stills and saved renders below can be viewed without installing it.

## Animation preview

![Excerpt from the committed backpropagation animation](docs/demo/backpropagation.gif)

This seven-second GIF comes from the existing [BackpropagationDemo.mp4](media/videos/BackpropagationDemo.mp4), starting at six seconds. The scene source is [backprop.py](backprop.py).

![The text HELLO WORLD! split into six token boxes, each with an arrow down to a token ID, ending on the caption TOKEN IDS READY FOR AI MODEL](docs/demo/tokenization.gif)

The whole 24-second `TokenizationDemo` scene from [AIPRO1.py](AIPRO1.py), rendered in December 2026 with ManimGL 1.7.2: "HELLO WORLD!" is split into tokens (step 1), and each token gets an ID (step 2). The token boundaries and IDs are example values written into the script, not a real tokenizer's output.

![The Lorenz attractor traced in blue and purple as the camera turns around it](docs/demo/lorenz.gif)

The 62-second `LorenzAttractor` scene from [lorenz.py](lorenz.py), sped up eight times.

## Stills from twelve scenes

Each picture is one frame of a 1080p render of the script named under it, made in November 2026 (the digit network in December) with ManimGL 1.7.2 (see [Which scripts render](#which-scripts-render)).

| | | |
| :---: | :---: | :---: |
| ![A pixel drawing of a digit feeding a network whose ten output bars score the digits 0 to 9](docs/stills/digit-network.png) | ![A 4-5-3 network with every connection highlighted during a forward pass, values beside each node](docs/stills/backprop.png) | ![A box between an input and an output arrow, opened to show four layers, one marked ERROR](docs/stills/black-box.png) |
| [NurNet.py](NurNet.py) | [backprop.py](backprop.py) | [black_box.py](black_box.py) |
| ![The text HELLO WORLD! split into six token boxes, each with an arrow to a token ID](docs/stills/tokenization.png) | ![A stack of labelled blocks from NVIDIA GPU hardware at the bottom up to tokenizer and embeddings at the top](docs/stills/ai-stack.png) | ![Line chart titled AI energy consumption by nation, 2020 to 2024, with lines for six countries and regions](docs/stills/ai-cost-by-nation.png) |
| [AIPRO1.py](AIPRO1.py) | [AI_breakdown.py](AI_breakdown.py) | [AIcost.py](AIcost.py) |
| ![Two pairs of overlapping curves for the average Democrat and average Republican, labelled 1994 and 2017; the 2017 pair sits further apart](docs/stills/ideology-distribution.png) | ![Bar chart titled Why people don't share their political views, with five reasons](docs/stills/political-silence.png) | ![A circle in four quadrants labelled exit, voice, neglect and loyalty, between active/passive and destructive/constructive axes](docs/stills/evln-quadrants.png) |
| [anotherComm.py](anotherComm.py) | [commReason.py](commReason.py) | [COMM201.py](COMM201.py) |
| ![A five-by-five likelihood and consequences grid with two labelled dots: Boeing 737 MAX crisis and Hurricane Katrina](docs/stills/risk-matrix.png) | ![Nine technology adoption curves from 2005 to 2023 with the Social Media line and one band of years highlighted](docs/stills/adoption-curves.png) | ![A black and white maze with coloured paths traced through it](docs/stills/maze.png) |
| [risk_matrix.py](risk_matrix.py) | [safety.py](safety.py) | [maze.py](maze.py) |

## Watch the saved renders

| Animation | Video | Source |
| --- | --- | --- |
| Backpropagation | [MP4](media/videos/BackpropagationDemo.mp4) | [backprop.py](backprop.py) |
| Black box | [MP4](media/videos/BlackBoxAnimation.mp4) | [black_box.py](black_box.py) |
| Satisfaction graph | [MP4](media/videos/SatisfactionGraph.mp4) | [satisfaction.py](satisfaction.py) |
| Technology literacy regression | [MP4](media/videos/TechLiteracyRegression.mp4) | [regres1.py](regres1.py) |

The saved renders let you inspect the work without installing Manim. They are historical outputs and may not match every later edit to the source scripts. More of them are under [media/videos](media/videos).

## Render a scene

The repository also holds a Python environment (`manim_env_311`), saved renders (`media`) and a copy of 3b1b's videos (`videos-master`): about 31,600 files and 810 MB. You don't need them to render a scene. This clone leaves them out and takes about 9 MB:

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/cadeKukk/manim_projects.git
cd manim_projects
git sparse-checkout set --no-cone '/*' '!/manim_env_311/' '!/videos-master/' '!/media/' '!/__pycache__/'
```

Then make a new virtual environment (the committed one contains machine-specific binaries) and render:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install manimgl numpy scipy "setuptools<81" "audioop-lts; python_version >= '3.13'"
manimgl black_box.py BlackBoxAnimation -w
```

The last two packages are there because ManimGL 1.7.2 imports `pkg_resources`, which newer Python environments don't include, and depends on `pydub`, which needs the `audioop` module that Python 3.13 removed. These steps were run on macOS with Python 3.11 and 3.14.

`-w` writes the video to `videos/` (set in `custom_config.yml`); add `--hd` for 1080p. Each script's scene class is in the tables below.

ManimGL needs its graphics and text-rendering dependencies, and FFmpeg to write video. Scenes that use LaTeX also need a TeX installation. `custom_config.yml` contains the local rendering settings; review its paths before rendering on another machine.

Manim Community uses a different API. Installing its `manim` package alone will not satisfy these scripts' `manimlib` imports.

## Which scripts render

Every scene below was run with `manimgl <script> <Scene> -w --hd` on ManimGL 1.7.2 and Python 3.11 (macOS, no TeX installed), each with a 15-minute limit. 35 of the 43 scenes finished.

### Neural networks and AI

| Script | Scene | What it shows | Result |
| --- | --- | --- | --- |
| [NurNet.py](NurNet.py) | `NeuralNetworkScene` | Pixel digits passed through a network with a score bar per digit | 84 s video |
| [NurNetIN.py](NurNetIN.py) | `NeuralNetworkScene` | The same, with the digit's pixels drawn as the input layer | 84 s video |
| [backprop.py](backprop.py) | `BackpropagationDemo` | Forward and backward passes over a 4-5-3 network, five iterations | 86 s video |
| [backprop3D.py](backprop3D.py) | `BackpropagationDemo3D` | A variant of the same demo | 93 s video |
| [backprop_gl_enhanced.py](backprop_gl_enhanced.py) | `BackpropGLVisualization` | A 3-4-2 network with labelled weights, forward pass then backpropagation | 54 s video |
| [backpropimp.py](backpropimp.py) | `NeuralNetworkForwardPass` | A question tokenized, embedded and passed through two hidden layers to an answer | 149 s video |
| [backpropimp.py](backpropimp.py) | `NeuralNetworkPulse` | Grids of dots merging into one layer | 15 s video |
| [neural_network_animation.py](neural_network_animation.py) | `NeuralNetworkAnimation` | A network with the output layer's formulas written beside it | 136 s video |
| [neural_network_animation_fixed.py](neural_network_animation_fixed.py) | `NeuralNetworkAnimation` | The same, with the formulas shortened to fit the frame | 136 s video |
| [main.py](main.py) | `SixLayerNeuralNetworkDemo` | Forward propagation through six layers | 30 s video |
| [imagenur.py](imagenur.py) | `PixelToInputLayerMapping` | A column of pixels wired to an input layer | 14 s video |
| [gpt101.py](gpt101.py) | `BasicNodeInteraction` | Two nodes and the weight on the connection between them changing | 22 s video |
| [black_box.py](black_box.py) | `BlackBoxAnimation` | A model as a closed box, then opened to show an error inside | 19 s video |
| [AIPRO1.py](AIPRO1.py) | `TokenizationDemo` | Text split into tokens and mapped to token IDs | 24 s video |
| [AI_breakdown.py](AI_breakdown.py) | `AIBreakdown` | The layers of an AI system, hardware to tokenizer | 14 s video |
| [AI_breakdown.py](AI_breakdown.py) | `DetailedDataFlow` | Seven steps from text input to output generation | 19 s video |
| [AIcost.py](AIcost.py) | `AICostByNation` | Line charts of AI energy use and spending by nation | 37 s video |
| [fruit_viz.py](fruit_viz.py) | `FruitEmbeddingVisualization` | Fruit names as connected points in 3D | 49 s video |
| [pet.py](pet.py) | `WordEmbeddingVisualization` | Words as connected points in 3D | 121 s video |

### Political science and communication coursework

| Script | Scene | What it shows | Result |
| --- | --- | --- | --- |
| [anotherComm.py](anotherComm.py) | `IdeologyDistribution` | Democrat and Republican ideology curves, 1994 and 2017 | 28 s video |
| [commReason.py](commReason.py) | `PoliticalSilenceReasons` | Bar chart of reasons people don't share political views | 12 s video |
| [COMM201.py](COMM201.py) | `QuadrantDiagram` | Exit, voice, loyalty and neglect quadrants | 7 s video |
| [HO_HA.py](HO_HA.py) | `HypothesisAnimation` | A null and an alternative hypothesis as text cards | 19 s video |
| [LAW.py](LAW.py) | `LawHierarchy` | Eternal, natural and human law as nested circles | 12 s video |
| [ATC_goals.py](ATC_goals.py) | `ATCGoals` | A five-point list for an "Allied Technology Collective" | 19 s video |
| [outro1.py](outro1.py) | `TechLiteracyScene` | "Lack of technological literacy" linked to technology and government | 22 s video |
| [risk_matrix.py](risk_matrix.py) | `RiskMatrix` | Two events placed on a likelihood and consequences grid | 19 s video |
| [satisfaction.py](satisfaction.py) | `SatisfactionGraph` | A bar per country, scrolled through from the top | 26 s video |
| [safety.py](safety.py) | `SatisfactionGraph` | Adoption curves for nine technologies, 2005 to 2023 | 23 s video |
| [techno_US.py](techno_US.py) | `SatisfactionGraph` | The same curves without axis numbers | 22 s video |
| [QR_Test.py](QR_Test.py) | `QRCode` | `qr_code.png` beside a scrolling list of data sources | 45 s video |
| [regres1.py](regres1.py) | `TechLiteracyRegression` | Regression plot | Stops: needs LaTeX |
| [police1.py](police1.py) | `PoliceSearch` | Three dots, each with a sight line | Stops: `Create` is not a ManimGL name |

### Mathematics, physics and games

| Script | Scene | What it shows | Result |
| --- | --- | --- | --- |
| [3body.py](3body.py) | `ThreeBodyProblem` | Three bodies with velocity arrows | 72 s video |
| [lorenz.py](lorenz.py) | `LorenzAttractor` | The Lorenz attractor traced in 3D | 62 s video |
| [cube_collision.py](cube_collision.py) | `CubeCollision` | A small and a large cube on a floor | 6 s video |
| [maze.py](maze.py) | `MazeGenerator` | A maze with paths traced through it | 20 s video |
| [network.py](network.py) | `NetworkAnimation` | Points in 3D joining into a network | Slow: 22 s of video after 15 minutes |
| [solitare.py](solitare.py) | `SolitaireAnimation` | Games of solitaire dealt and played | Did not finish in 15 minutes |
| [tetris.py](tetris.py) | `TetrisAnimation` | A game of Tetris playing itself | Did not finish in 15 minutes |
| [tetrisnur.py](tetrisnur.py) | `TetrisAnimation` | The same with a three-piece queue | Did not finish in 15 minutes |
| [primeset.py](primeset.py) | `RiemannExplanation` | The Riemann hypothesis, step by step | Stops: needs LaTeX |
| [twinprimes.py](twinprimes.py) | `TwinPrimesHarmonicSeries` | Twin primes and the harmonic series | Stops: `Axes` does not accept `x_length` |

### Helper scripts

- [maintest.py](maintest.py) is a menu that looks for `manim_env_311/bin/manimgl` and runs one of four of the network scenes with it.
- [run_backprop_gl.py](run_backprop_gl.py) calls the Manim Community command (`manim ... --renderer=opengl`) on `backprop_gl_enhanced.py`. That script imports `manimlib`, so render it with `manimgl` as above.

## Code from other projects

- `videos-master/` is a copy of [3b1b/videos](https://github.com/3b1b/videos), the source of the 3Blue1Brown videos. It keeps its own README and licence (`videos-master/LICENSE.txt`, CC BY-NC-SA 4.0).
- [dimbi.py](dimbi.py) is an edited copy of `videos-master/_2024/puzzles/added_dimension.py` from that project.
- [example_scenes.py](example_scenes.py) and [setout.py](setout.py) are two identical copies of an earlier version of ManimGL's [example_scenes.py](https://github.com/3b1b/manim/blob/master/example_scenes.py).
- `custom_config.yml` starts from ManimGL's default configuration, with a black background, 60 fps and a few default colours changed.

## Recreate the GIFs

```sh
ffmpeg -ss 6 -i media/videos/BackpropagationDemo.mp4 -t 7 \
  -vf 'fps=12,scale=800:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse' \
  docs/demo/backpropagation.gif
```

The tokenization GIF is made the same way from a fresh render (`manimgl AIPRO1.py TokenizationDemo -w --hd`):

```sh
ffmpeg -i videos/TokenizationDemo.mp4 \
  -vf 'fps=12,scale=800:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=64[p];[s1][p]paletteuse=dither=none' \
  docs/demo/tokenization.gif
```

The Lorenz GIF is the whole scene at eight times the speed (`manimgl lorenz.py LorenzAttractor -w --hd`):

```sh
ffmpeg -i videos/LorenzAttractor.mp4 \
  -vf 'setpts=PTS/8,fps=8,scale=480:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=16[p];[s1][p]paletteuse=dither=none' \
  docs/demo/lorenz.gif
```

The first two GIFs use 12 frames per second at 800 pixels wide; the Lorenz one uses 8 at 480. The MP4 link above retains the full saved backpropagation animation.
