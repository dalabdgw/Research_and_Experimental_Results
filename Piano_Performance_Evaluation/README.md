# Piano Performance Evaluation
Piano Performance Evaluation is an automatic performance evaluation model based on hand craft algorithm and BERT that automatically
compares and evaluates MIDI data to evaluate a player's piano performance and to provide some feedbacks.
## Table of Contents
- [1. Overview](#chapter-1)
- [2. Data](#chapter-2)
- [3. Examples](#chapter-3)
- [4. Results](#chapter-4)
- [5. License](#chapter-5)

## Overview <a id="chapter-1"></a>
You can clone the repository and initialize it as follow.
```
  $ https://github.com/dalabdgw/Research_and_Experimental_Results.git
  $ cd Research_and_Experimental_Results/Piano_Performance Evaluation
  
  # Install the dependencies
  $ python3 -m pip install -r ./Research_and_Experimental_Results/Piano_Performance Evaluation/requirements.txt
```
The repository contains two models to assessment the piano performance automatically.

1. The hand-cratfted model is that automatically compares and evaluates MIDI data using mathematical logic and algorithms.

2. The bert-based model is that automatically evaluates MIDI data using cosine similarity of pretrained BERT model.

## Data <a id="chapter-2"></a>
1. The explanation on features
2. How to extract major features from midi
3. Dataset
4. Preprocessing

## Examples <a id="chapter-3"></a>
1. Hand-Crated Model

2. Bert-Based Model

## Results <a id="chapter-4"></a>
- Correlation Matrix between Hand-Crafted model and Bert-Based Model

## License <a id="chapter-5"></a>
- This project is licensed under the <a href="https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/LICENSE">MIT License.</a>
