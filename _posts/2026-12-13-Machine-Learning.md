---
layout: post
title: "Machine Learning"
date: 2026-12-13
---
## INTRODUCTION TO MACHINE LEARNING
Domain Hierarchy:- 
<div class="mermaid">
flowchart LR
    A[Artificial Intelligence] --> B
    B[Machine Learning] --> C[Deep Learning]
    
</div>

### Artificial Intelligence 
Teaching Machines(Programms) to 'learn' and reason like humans.

### Machine Learning
Subdomain of AI where computers are taught to learn without implicite programming.

### Deep Learning
Subdomain of machine learning where *neural networks* learn from huge amounts of data.

**Difference Between Machine Learning and Programming**
PROGRAMMING:-
<div class="mermaid">
flowchart LR
    input --> A[COMPUTER]
    data  --> A
    A --> output
</div>
ML:-
<div class="mermaid">
flowchart LR
    output --> B[COMPUTER]
    data --> B
    B --> input
</div>
## Machine Perception
This is about building a machine which can learn to perform pattern recognition, which is enabled by deploying different machine learning algorithms.
Patters include:-
--speech recognition
--finger print detection
--OCR (Optical Character Recognition)

Let us focus on the example of Computer Vision for pattern recognition.

### Computer Vision (CV)
This is a field which deals with enabling computers to see, identify, process images in a manner similar to humans.

**COMPUTER VISION PROCESS**
<div class="mermaid">
flowchart LR
    A[CAMERA - Image Acquision] --> B[IMAGE PROCESSING - Pre-processing]
    B --> C[PATTERN RECOGNITION & AI ALGO - Decision making]
</div>
**HUMAN VISION PROCESS**
<div class="mermaid">
flowchart LR
    S[SEEING] --> P[PROCESSING] --> I[INTELLIGENT DECISION]
</div>
**FUNDAMENTAL STEPS IN IMAGE PROCESSIGN**
* Preprocessing - Image enhancement and image reconstruction
* Segmentation - Isolating objects within the image
* Feature Extraction - raw image pixel conversion to numerical features like:- edges, corners, texture and deep embedding
* Classification - Object identification (target)

### PATTERN RECOGNITION
**Pattern** :- A object, process or event which can be given a distinct name. (something which reoccurs with consistency)

**Pattern Class** :- A group of patterns sharing some attributes and originating from the same place (source).

**Recognition / Classification** :- assigning objects a prescribed class.
**Classifier** :- any machine which carries out classification.

### APPROCHES TO PATTERN RECOGNITION (PR)
* **Statistical PR** - based on underlying statistical model of patterns and classes.
* **Structural (or syntactic) PR** - pattern classes which are represented by means of formal structures like grammar, strings, automata, etc. (used for pattern description)
* **Neural Networks** - classifier is represented as a network of cells modeling neurons of the human brain (connectionist approach - taking inspiration from brain architecture)

### UNDERSTANDING PATTERN RECOGNNITION PIPELINE FOR CV

![Image explains PR process and feedback loop](/images/pr-pipeline.png.png)
Fig1:- Image explains PR process and feedback loop
<div class="mermaid">
flowchart LR
    A((Patters)) --> [Measured Values] --> [Feature value] --> X[Feature Vector]
</div>
X = [x1, x2, ... , xd]
<div class="mermaid">
flowchart LR
    X --> A[CLASSIFIER] --> D[Decision Making]
    D --> Hard decision
    D --> Soft decision
</div>
<div class="mermaid">
flowchart LR
    T[Hard Decision] --> R[DISCRETE BOUNDNAARY - USES CLASSICAL SET THEORY]
    Y[Soft Decision]--> G[USES FUZZY LOGIC]
</div>
**HARD DECISION**
![Fig2](/images/hard-decision.png.png)
Fig2:- Image shows two different pattern classes w1 and w2, with each element having probability 1 of belonging to their respective classes.

**SOFT DECISION**
![Fig3](/images/soft-decision.png)
Fig3:- Image shows two distinct patten classes w1 and w2, with certain elements, *say near the decision boundary*, are assigned a probability between 0-1, exclusive.

**Membership Grade (μ)**
This is that probability we mentioned in the description of fig1 and fig2.

**DECSION BOUNDARY - FEATURE CLASSIFICATION**
![fig4](/images/decision-boundary.png)
Fig4:- Image shows the distinction between good and bad features. This made by evaluating how linear the decision boundary is.

**CRTICALITY OF FEATURE SELECTION IN PATTERN RECOGNITION**
let X be a 'd' dimensional feature vector.
<div class="mermaid">
flowchart LR
    X --> D[[x1,x2,...,xd]]
</div>
Here x_i is a feature which reveals a certain information about the pattern. 
*Good Features* are those which are not affected by other features and don't influence other features.

### PATTERN CLASSIFICATION (PC)
PC is the process of information reduction and info mapping
**INFORMATION MAPPING IN PC**
![fig5](/info-map.png)
Fig5:- The images shows information is mapped from each set to another.
The overlapping within the pattern space, is due to the possibility that the a class can have attributes of different patterns.

**THE MAIN CHALLENGE OF PC**
The previous fig shows a mapping from the pattern space and class membership space to the measurement space, however, in PC *measurements need to be mapped into class membership space*
meaning a reverse mapping
![Fig6](/mapping.png)
Fig6:- The image shows the inverse classification.

**DEFINITION OF PATTERN RECOGNITION**
Determining the probability of a Fisher Vector (X), belonging to a particular class, within a class membership.
<div class="mermaid">
flowchart LR
    T[P(wi|X)] --> C[TARGET]
</div>
Here, X is the posterior probability.
*Intuitively, we must find the probability of the class being wi given X is the Fisher vector.*

**This is the core idea behind statistical machine learning**

### SUPERVISED LEARNING
For each class, corresponding training data is available.
The following figure shows this:-
![Fig7](/images/supervised-learning.png)
<div class="mermaid">
flowchart LR
    P[PATTERN CLASS] --> T[TRAIN MODEL] --> M[TEST MODEL]
</div>
### UNSUPERVISED LEARNING
The fisher vector X is obtained and based on some *similarity* it is grouped or *clustered together* with other groups which have the similar features.
These *similarities* are determined through a distance function.
**DECISION BOUNDARY CONDITION** :- 
g<sub>k</sub>(X) = g<sub>m</sub>(X)
**LINEAR DISCRIIMINANT FUNCTION** :- 
g<sub>i</sub>(X) is expressed as:-
w<sub>i</sub><sup>T</sup>X + w<sub>o<sub>i</sub></sub>
where :- 
**w<sub>i</sub>** -> d*1 vector (**weight**) for class w<sub>i</sub>
**w<sub>o<sub>i</sub></sub>** -> Bias

## COMPONENTS OF PR SYSTEM
![Fig8](/images/components-PR.png)
-**Sensors and Preprocessing**
-**Feature Extraction** :- aims to create *discriminative features* which are suitable for good classification.
-**Teacher (Supervised Learning)** :- provides information about hidden state - this refers to the training data and ground-truth feedback, it's also referred to as a supervisor.
-**Learning algorithm** - sets PR from training examples.

### PR EXAMPLE (JOCKEY AND HOOPSTER RECOGNITION)
TASK:- Identify whether given pattern matches with the class of *Jockey* or *Hoopster*.\
**The set of hidden states is Y** = {H,J}\
*HIDDEN STATE:- An unobservable which creates an observable output.*\
**Feature Space is X** = R<sup>2</sup>\
Here, **x** = [x1,x2], x1-> HEIGHT, x2-> WEIGHT\
<u>Training example</u> -> {(**x**1,y1),...,(**x**<sub>i</sub>,y<sub>i</sub>)}\
![Fig9](/images/graphical-rep.png)

**FEATURE EXTRACTION**
Task:- Extract features which are good for classification.
**Good features** -> *Objects from the same class have similar features value
                  -> *Objects from different classes have different value
![Fig10](/images/feature.png)

**CLASSIFIER**
A classifier partitions a feature space 'X' into class-labeled regions such that:-
X = X<sub>1</sub> U X<sub>2</sub> U ... U X<sub>|Y|</sub>
and intersection of all the regions is 0, with no overlap.

TARGET OF A CLASSIFIER:- Determining which region a particular feature vector **x** belongs to.

**REPRESENTATION OF A CLASSIFIER**
It is represented as a set of determinant functions:-
            g<sub>i</sub>(**X**):X -> **R**,i=1,...,|c|
It assigns a feature vector **X** to a class *i*, if:-  
            g<sub>i</sub>(**X**)>g<sub>j</sub>(**X**) for all j!=i
![Fig11](/images/classifier.png)

    

















 
