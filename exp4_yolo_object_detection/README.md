# Experiment 4: Object Detection using YOLO

*Lab record: Exercise No. 8*

## Aim

To implement object detection using the YOLO algorithm with Python and OpenCV, and to identify multiple objects in an image.

## Theory

**Object detection** is a computer vision technique used to identify and locate objects within an image or video.

**YOLO (You Only Look Once)** is a deep learning model that performs detection in a **single forward pass** of a neural network, which makes it fast enough for real-time use. Unlike region-based methods, YOLO divides the image into a grid and directly predicts bounding boxes along with class probabilities, which reduces computation time.

YOLO uses pre-trained models such as **YOLOv3**, trained on large datasets like **COCO** (80 classes), so it can detect many object classes such as persons, vehicles and everyday objects. In this experiment OpenCV and NumPy are used to build the detection pipeline:

1. The input image is resized to **416 × 416** and scaled to 0–1 (`1/255 = 0.00392`).
2. The image is passed through the network, which outputs candidate boxes with confidence scores and class probabilities.
3. Boxes with confidence below **0.5** are discarded.
4. **Non-Max Suppression (NMS)** removes overlapping boxes for the same object (threshold **0.4**).
5. The remaining boxes are drawn on the image with their labels and confidence scores.

| File | Contents |
|------|----------|
| `yolov3.weights` | Trained network weights |
| `yolov3.cfg` | Network configuration |
| `coco.names` | Names of the 80 COCO classes |

## Procedure

1. Open a terminal and update Ubuntu:

   ```bash
   sudo apt update && sudo apt upgrade
   ```

2. Install Python 3 and pip if not already installed, and verify the installation:

   ```bash
   sudo apt install python3 python3-pip
   python3 --version
   pip3 --version
   ```

3. Install the required libraries:

   ```bash
   pip3 install opencv-python numpy
   ```

4. Create a project directory and go into it:

   ```bash
   mkdir ~/yolo_detection && cd ~/yolo_detection
   ```

5. Download the YOLOv3 model files (weights, configuration file and COCO class names):

   ```bash
   wget https://pjreddie.com/media/files/yolov3.weights
   wget https://raw.githubusercontent.com/pjreddie/darknet/master/cfg/yolov3.cfg
   wget https://raw.githubusercontent.com/pjreddie/darknet/master/data/coco.names
   ```

6. Verify that all the required files are in the project folder:

   ```bash
   ls
   ```

7. Copy a test image into the project directory and name it `image.jpg`.
8. Create the Python script file `yolo.py` and write the YOLO detection code ([`yolo.py`](yolo.py) in this folder).
9. Run the script. It displays the output image with the detected objects. Press any key to close the window.

   ```bash
   python3 yolo.py
   ```

## Code

[`yolo.py`](yolo.py): Python script for object detection. It loads YOLOv3, runs detection on `image.jpg`, applies non-max suppression, and draws the bounding boxes, labels and confidence scores.

## Output

Attach the output image with the detected objects.

| Image | Objects present | Objects detected (label) | Confidence |
|-------|-----------------|--------------------------|------------|
| 1 | | | |
| 2 | | | |

## Result

Object detection was implemented using the YOLOv3 algorithm with Python and OpenCV, and multiple objects in the image were identified with their labels and confidence scores.
