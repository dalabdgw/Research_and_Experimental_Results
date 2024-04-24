# Piano Performance Evaluation
Piano Performance Evaluation is an automatic performance evaluation model based on hand craft algorithm and BERT that automatically
compares and evaluates MIDI data to evaluate a player's piano performance and to provide some feedbacks.
## Table of Contents
- [1. Overview](#chapter-1)
- [2. MIDI Data](#chapter-2)
- [3. Data Acquisition Application](#chapter-3)
- [4. Usage](#chapter-4)
- [5. Results](#chapter-5)
- [6. License](#chapter-6)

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

## MIDI Data<a id="chapter-2"></a>
1. The explanation on features

   |feature|description|
   |:--:|:--:|
   |sec|Represents the time at which the MIDI event occurred, measured in 1ms.|
   |msg_type|Indicates the type of MIDI message, identifying events such as note_on and note_off.|
   |note|Represents the played note, expressed as a MIDI note number.|
   |velocity|Indicates the intensity of the note, with higher values representing stronger performances.|
   |dynamic|Represents the musical dynamic level, used to convey the intensity or strength of the performance.|
   |accent|Represents emphasis or accentuation, representing the strength or emphasis of the performance. A value of 1 indicates presence of accent, while 0 indicates absence.|
   |count|Indicates how many notes (pitches) were pressed within 1ms.|
   |main_vol|Indicates the overall volume.|
   |depth|Indicates the depth of a specific effect.|
   |pedal|Represents the status of the pedal.|
   |pan|Indicates the balance between left and right channels of the audio signal.|

2. MIDI Extraction & Preprocessing

3. Dataset
```bash
data
├── csv
│   ├── piano_performance
│   └── score
└── midi
```

- csv
  - piano_performance: Contains CSV files with major features extracted.
  - score: Contains CSV files with evaluation scores for the performances.
- midi: Contains MIDI files with piano performance data.

## Data Acquisition Application <a id="chapter-3"></a>
  |Data Acquisition Application|
  |:--:|
  |<img src="https://github.com/dalabdgw/Data_Acquisition_Application/raw/master/documents%2FAssets%2Ficons%2Fgithub_main_icon%28200x200%29.png" />|
  |<a href="https://github.com/dalabdgw/Data_Acquisition_Application">Read More</a>|

- The data acquisition application for this project is designed to gather piano performance data in MIDI format, along with scores evaluated by humans based on both formalized and non-formalized criteria.
- Major features of this application include:
  - MIDI Importing: Importing piano performances in MIDI file format.
  - Criteria Addition: Add evaluation criteria to the recorded MIDI files, dividing them into formalized criteria that can be standardized and non-formalized criteria that cannot.
  - Human Score Collection: Input scores evaluated by humans and save them alongside the MIDI files.
- This application facilitates the collection and management of research and experimental data by allowing for the capture of both standardized and subjective evaluation scores alongside MIDI performance data.

## Usage <a id="chapter-4"></a>
1. Hand-Crated Model & Bert-Based Model
```
# 1. Load the Hand-Crated model.
# 2. Input the piano performance data.
# 3. The model will evaluate the piano performance automatically and output the results.
```

2. Examples
```
# To be added.
```

## Results <a id="chapter-5"></a>
- Correlation Matrix between Hand-Crafted Model and Bert-Based Model
  - The correlation matrix between the Hand-Crafted model and Bert-Based model yields the following results:
    - To be added.

- Correlation Matrix between Human Evaluation and Hand-Crafted Model
  - The correlation matrix between the Human Evaluation and Hand-Crafted model yields the following results:
    - To be added.
      
- Correlation Matrix between Human Evaluation and Bert-Based Model
  - The correlation matrix between the Human Evaluation and Bert-Based model yields the following results:
    - To be added.
    
## License <a id="chapter-6"></a>
- This project is licensed under the <a href="https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/LICENSE">MIT License.</a>
