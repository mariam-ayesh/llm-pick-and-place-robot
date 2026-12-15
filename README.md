# LLM-Controlled Pick-and-Place Robot

An agentic AI system in which an LLM (Gemini API, through function calling) interprets natural-language commands and converts them into physical pick-and-place actions on a Dobot Magician Lite robotic arm.

Type a request in plain English, such as *"pick up the blue block and place it to the right of the yellow block"*. Gemini calls Python functions (tools) that look through a camera, find the colored blocks and move the arm.

![The arm placing the yellow block in front of the red block after a typed request](docs/llm_pick_and_place_demo.gif)

[Watch the full demo video (56 s)](docs/llm_pick_and_place_demo.mp4)

![Camera view with detected blocks and their pixel coordinates](docs/block_detection.jpg)
*The camera tool's view: each block is detected by color and labeled with its pixel position before the arm moves.*

**Project dates:** October – December 2025, solo graduate project at Arizona State University.

## Hardware
- Dobot Magician Lite robotic arm with suction cup, connected by USB
- A USB camera looking down at the work area
- Small colored blocks (blue, green, yellow, red)

## How it works
```
typed request -> Gemini (function calling) -> tool calls -> camera + robot arm
```
1. `LLM_ROBOT.py` sends the request to Gemini (`gemini-2.5-flash`) together with a list of tools.
2. Gemini answers with function calls, which `call_function.py` runs:
   - **Camera tools** (`Robot_Tools/Camera_Capture_Tools.py`): capture a frame, find blocks by color with HSV thresholding, and save their pixel positions to `captures/capture_scene.json`.
   - **Motion tools** (`Robot_Tools/Robot_Motion_Tools.py`): connect to the arm, move home, move to positions, and convert camera pixels to robot X/Y with a calibrated affine matrix.
   - **Pick-and-place tool** (`Robot_Tools/Pick_Place_Tool.py`): picks a block and places it left, right, in front of, behind or on top of another block.
3. The results go back to Gemini, which keeps calling tools until the task is done (up to 20 steps).

The agent also has simple file tools (`Helper_Functions/file_handling.py`) limited to the project folder.

## How to run it
1. Install Python 3.10+ and the packages:
   ```
   pip install -r requirements.txt
   ```
2. Get a Gemini API key from Google AI Studio. Copy `.env.example` to `.env` and put your key in it. **Never commit `.env`** (it is already in `.gitignore`).
3. Connect the Dobot and find its port (`ls /dev/tty*` on macOS/Linux, `COM3` etc. on Windows). Set `default_port` in `config.py`.
4. Calibrate for your own setup: the pixel-to-robot matrix `M` and the heights in `config.py` match the original workspace and camera position.
5. Run:
   ```
   python LLM_ROBOT.py "pick up the blue block and place it to the right of the yellow block"
   ```
   Add `--verbose` as a second argument to print token usage.

## Tools
Python, Gemini API (function calling), OpenCV, NumPy, pydobot, python-dotenv
