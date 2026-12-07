# Experiment 4: Object Detection using YOLO

## Objective

Detect and identify objects in an image using the YOLOv3 deep learning model with OpenCV and Python.

## Theory

### Object detection

Object detection finds **what** objects are in an image (class label) and **where** they are (bounding box).

### YOLO (You Only Look Once)

YOLO is a real-time object detection algorithm. It looks at the whole image **only once**, in a single pass through a convolutional neural network (CNN), so it is fast enough for robot vision.

1. The input image is resized to **416 × 416** and scaled to the range 0–1 (`1/255 = 0.00392`).
2. The network divides the image into a grid. Each grid cell predicts bounding boxes, each with:
   - box centre (x, y), width and height,
   - a confidence score,
   - class probabilities for the 80 **COCO** classes (person, car, bottle, cup, etc.).
3. Boxes with confidence below a threshold (**0.5**) are discarded.
4. **Non-Max Suppression (NMS)** removes overlapping boxes for the same object and keeps the one with the highest confidence (NMS threshold **0.4**).

### Files used

| File | Contents |
|------|----------|
| `yolov3.weights` | Trained network weights |
| `yolov3.cfg` | Network architecture |
| `coco.names` | Names of the 80 COCO classes |

## Procedure

1. Install the dependencies:

   ```bash
   pip3 install opencv-python numpy
   ```

2. Download the YOLOv3 files into this folder:

   ```bash
   wget https://pjreddie.com/media/files/yolov3.weights
   wget https://raw.githubusercontent.com/pjreddie/darknet/master/cfg/yolov3.cfg
   wget https://raw.githubusercontent.com/pjreddie/darknet/master/data/coco.names
   ```

3. Put a test image in this folder and name it `image.jpg`.
4. Run the program:

   ```bash
   python3 code.py
   ```

5. A window shows the image with a green bounding box, label and confidence for each detected object. Press any key to close it.
6. Repeat with different images and note the results.

## Code

[`code.py`](code.py): loads YOLOv3, runs detection on `image.jpg`, applies non-max suppression, and draws the boxes and labels.

## Observation

| Image | Objects present | Objects detected (label) | Confidence | Missed / wrong detections |
|-------|-----------------|--------------------------|------------|---------------------------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## Result

Objects in the images were detected using YOLOv3, and their class labels, confidence scores and bounding boxes were displayed.
