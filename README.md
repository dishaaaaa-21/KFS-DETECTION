# KFS-DETECTION
Project Description
This project leverages the YOLOv8 Oriented Bounding Box (OBB) framework to detect and classify multiple object categories from images with high precision and speed. The primary goal is to identify and localize four types of regions: blue kfs, kfs, objects, and background within complex scenes.

Problem Statement
Traditional object detectors often struggle with objects at unusual angles or with overlapping boundaries. By using oriented bounding boxes, this project demonstrates improved recognition for objects that aren't perfectly aligned with the image axes, leading to more robust and realistic detection in diverse situations.

Approach
The dataset consists of images manually labeled in the YOLO OBB format, enabling the detection of slanted and rotated objects.

A YOLOv8 model is trained to distinguish between visually similar categories, including subtle cases such as kfs and blue kfs.

Performance evaluation is conducted using mean Average Precision (mAP) scores and a confusion matrix to diagnose and improve model misclassifications.

Significance
This project provides a scalable template for advanced object detection tasks where orientation and fine-grained category distinction matter. The approach is suitable for real-world applications in robotics, smart surveillance, quality assurance, and more.
