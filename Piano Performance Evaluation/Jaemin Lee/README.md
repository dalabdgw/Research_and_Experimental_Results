# 🎹 Piano Performance Evaluation Dataset

This repository contains a structured dataset for evaluating piano performances using both machine learning and human assessment.

---

## 📁 Folder Structure

data/ ├── ground_truth/ # Aligned reference scores │ ├── midi/ # MIDI format │ └── musicxml/ # MusicXML format │ ├── performances/ # Performance recordings │ ├── midi/ # Human-performed MIDI │ └── audio/ # Corresponding audio (WAV/MP3) │ └── evaluations/ # Human evaluation results ├── numerical/ # Quantitative ratings (CSV) └── comments/ # Qualitative feedback (TXT/CSV)

metadata/ # Performer and piece info scripts/ # Preprocessing or analysis scripts

---

## 📦 Dataset Overview

- **Ground Truth**  
  Aligned scores in MIDI and MusicXML formats.

- **Performances**  
  MIDI and audio recordings of real piano performances.

- **Evaluations**  
  Human expert and peer assessments:
  - Numerical scores (e.g., expressiveness, accuracy)
  - Textual feedback or comments

---

## 📜 License

All data provided under the [CC BY 4.0 License](https://creativecommons.org/licenses/by/4.0/).

---

## 🙋 Citation

Please cite this dataset as:
@misc{pianoeval2025, title={PianoEval: A Dataset for Evaluating Expressive Piano Performance}, author={Your Name and Collaborators}, year={2025}, note={GitHub repository}, url={https://github.com/yourusername/Research_and_Experimental_Results} }

---

🚧 *This dataset is under construction. Stay tuned for updates!*
