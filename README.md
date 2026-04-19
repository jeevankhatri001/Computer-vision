# Computer Vision Practice

A beginner-friendly OpenCV workspace for practicing image reading, video capture, webcam input, resizing, and drawing basic shapes/text with Python.

## Project Structure

```text
.
+-- basic/
|   +-- draw.py
|   +-- read.py
|   +-- rescale.py
+-- Faces/
|   +-- train/
|   +-- val/
+-- Photos/
+-- READ_image/
|   +-- readImageVideosWebcam.py
+-- Videos/
```

## Requirements

- Python 3
- OpenCV
- NumPy

Install the dependencies:

```bash
pip install opencv-python numpy
```

## How to Run

Run commands from the project root:

```bash
cd "c:\Jeevan\Computer vision"
```

### Read and Display a Video

```bash
python basic/read.py
```

This opens `Videos/dog.mp4` in an OpenCV window. Press `d` to close the video window.

### Draw Shapes and Text

```bash
python basic/draw.py
```

This creates a blank image and demonstrates drawing a line and adding text. Some rectangle, circle, and color-fill examples are included as commented code.

### Webcam Capture and Resizing

```bash
python basic/rescale.py
```

This opens the default webcam and sets the capture size to `600x400`. Press `d` to stop the webcam window.

## Assets

- `Photos/` contains sample images used for image-processing practice.
- `Videos/` contains sample videos for video-processing practice.
- `Faces/` contains training and validation images for face-recognition or classification experiments.

## Notes

- OpenCV windows usually need keyboard focus before key presses like `d` are detected.
- If a webcam script does not open, make sure your camera is connected and not being used by another application.
- Use forward slashes or raw strings for Windows paths inside Python, for example `Photos/cat.jpg` or `r"C:\path\to\image.jpg"`.
