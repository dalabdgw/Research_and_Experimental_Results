# 🎹 Piano Performance Evaluation Dataset

This dataset is built to support the analysis and comparison of expressive piano performances across five composers and multiple performers. It also contains perceptual evaluations provided by both human raters and a rule-based model (Hand_Craft).

The focus of this repository is to provide structured access to:
- 🎼 Target (score-aligned) reference data
- 🎧 Performance data from human performers
- 📝 Evaluation data from both human raters and a computational model

---

## 📁 Folder Structure

```text
data/
├── ground_truth/                # Target/reference data
│   ├── jeo/
│   │   ├── bach/
│   │   │   ├── bach_note_perfect1_score.csv
│   │   │   ├── ...
│   │   └── ...
│   └── hyunsung/
│       ├── chopin/
│       │   ├── chopin_dynamic_bad2_score.csv
│       │   └── ...
│
├── performances/               # Human performer data
│   ├── jungwook/
│   │   ├── mozart/
│   │   │   ├── mozart_pedal_perfect_score.csv
│   │   │   └── ...
│   │   └── ...
│   └── jihyun/
│       ├── beethoven/
│       │   ├── beethoven_note_bad1_score.csv
│       │   └── ...
│
├── evaluations/                # Evaluations from raters and model
│   ├── raters/                 # Human raters: 김진희, 박재오, 유현성, 이정욱
│   │   ├── jihyun/
│   │   │   ├── bach/
│   │   │   │   ├── bach_note_perfect2_score.csv
│   │   │   │   └── ...
│   │   └── ...
│   └── hand_craft/            # Scores from model
│       ├── jinhee/
│       │   ├── chopin_prelude/
│       │   │   ├── chopin_prelude_dynamic_bad_score.csv
│       │   │   └── ...
│       └── ...
```

---

## 📦 Dataset Composition

- **Composers Included**: Bach, Beethoven, Chopin, Chopin Prelude, Mozart
- **Performers**: jeo, jungwook, jihyun, jinhee, hyunsung
- **Evaluators**: 김진희, 박재오, 유현성, 이정욱 + Hand_Craft model

Each piece is annotated under the following categories:
- `note`, `dynamic`, `pedal`
- `perfect1`, `perfect2`, `bad1`, `bad2`

Each file is a `.csv` file named as:
`[composer]_[category]_[performance_quality]_score.csv`

---

## 🧾 License

This dataset is distributed under **CC BY 4.0 License**. Use is permitted with proper attribution.

---

## 📚 Citation

Please cite this project as:

```bibtex
@misc{pianoeval_project,
  title={Piano Performance Evaluation Dataset with Human and Model Scores},
  author={Your Research Group},
  year={2025},
  note={GitHub repository},
  url={https://github.com/your-org/pianoeval}
}
```

---

More files and details coming soon!
