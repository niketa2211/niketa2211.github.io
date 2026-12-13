---
layout: post
title: "Machine Learning"
date: 2026-12-13
---
## INTRODUCTION TO MACHINE LEARNING
Domain Hierarchy:- 
```mermaid
flowchart LR
    A[Artificial Intelligence] -> B
    B[Machine Learning] -> C
    C[Deep Learning]
```

### Artificial Intelligence 
Teaching Machines(Programms) to 'learn' and reason like humans.

### Machine Learning
Subdomain of AI where computers are taught to learn without implicite programming.

### Deep Learning
Subdomain of machine learning where *neural networks* learn from huge amounts of data.

**Difference Between Machine Learning and Programming**
PROGRAMMING:-
```mermaid
flowchart LR
    input -> A[COMPUTER]
    data  -> A
    A -> output
```
ML:-
```mermaid
flowchart LR
    output -> B[COMPUTER]
    data -> B
    B -> input
```
## Machine Perception
This is about building a machine which can learn to perform pattern recognition, which is enabled by deploying different machine learning algorithms.
Patters include:-
--speech recognition
--finger print detection
--OCR (Optical Character Recognition)

Let us focus on the example of Computer Vision for pattern recognition.

### Computer Vision
This is a field which deals with enabling computers to see, identify, process images in a manner similar to humans.

**COMPUTER VISION PROCESS**
```mermaid
flowchart LR
    A[CAMERA - Image Acquision] -> B[IMAGE PROCESSING - Pre-processing]
    B -> C[PATTERN RECOGNITION & AI ALGO - Decision making]
```
**HUMAN VISION PROCESS**
```mermaid
flowchart LR
    [SEEING] -> [PROCESSING] -> [INTELLIGENT DECISION]
```
**FUNDAMENTAL STEPS IN IMAGE PROCESSIGN**
* Preprocessing - Image enhancement and image reconstruction
* Segmentation - Isolating objects within the image
* Feature Extraction - raw image pixel conversion to numerical features like:- edges, corners, texture and deep embedding

