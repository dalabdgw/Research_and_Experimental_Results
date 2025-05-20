## 📁 Input Data

All experiments in this repository are based on a shared dataset extracted from `extract_avg.zip`. This zip file contains evaluation scores structured by evaluator, piece, and performer, as shown below:

'''
extract_avg/
├── 김진희/
│ ├── beethoven/
│ │ ├── jinhee/
│ │ │ ├── beethoven_note_perfect1.csv
│ │ │ ├── beethoven_pedal_bad1.csv
│ │ │ └── ...
│ └── ...
├── 박재오/
│ └── ...
└── ...
'''

- **Evaluators**: 김진희, 박재오, 유현성, 이정욱  
- **Pieces**: Bach, Beethoven, Mozart, Chopin, Chopin Prelude  
- **Performers**: hyungsung, jeo, jihyun, jinhee, jungwook  
- Each CSV file contains segment-level scores across 13 evaluation criteria (e.g., Tone, Rhythm, Interpretation, etc.)

All experiments begin by unzipping and traversing this structure to load and aggregate evaluation data.

### 📄 File Naming Convention

Each score file follows the format:
{piece}{criterion}{version}.csv
- **piece**: Name of the musical piece (e.g., `chopin_prelude`, `beethoven`)
- **criterion**: Evaluation focus such as `note`, `dynamic`, `pedal`
- **version**: A performance variation or quality label (e.g., `perfect`, `perfect1`, `bad2`)

**Examples:**
- `chopin_prelude_pedal_perfect.csv`
- `mozart_note_bad1.csv`

---

## 1. Evaluator Consistency by Piece

**Purpose**  
To assess the consistency of evaluator pairs for each musical piece using Pearson correlation coefficients.

**Method**  
1. For each performer and piece, the correlation between every pair of evaluators (out of 4) was calculated based on the mean of their score files.
2. Each evaluator pair (e.g., Kim–Park) was analyzed across all performers for a given piece.
3. Final values represent the **average correlation** between each evaluator pair, aggregated by piece.

**Summary**  
The heatmap below illustrates how consistently each evaluator pair rated performances across five musical pieces. High correlation (closer to 1.0) indicates high agreement. Notably:
- Evaluator agreement was strongest in *Chopin Prelude* and *Beethoven Sonata*.
- *Chopin Nocturn* showed particularly low agreement across all pairs, suggesting it may be more subjective or inconsistently evaluated.

**Visualization** 

![Evaluator Consistency](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/1.%20%EC%A0%84%EC%B2%B4%20%EC%97%B0%EC%A3%BC%EC%9E%90%EB%93%A4%EA%B0%84%20%EC%9D%BC%EA%B4%80%EC%84%B1/evaluator_consistency_by_piece.png?raw=true)

---

## 2. Formalization Comparison

**Purpose**  
To investigate how evaluator consistency varies depending on whether the evaluation criteria are more formal (objective) or less formal (subjective).

**Method**  
1. Scores were split into two groups:
   - **FC (Formal Criteria)**: e.g., pitch accuracy, dynamics, pedaling.
   - **HFC (Human/Fuzzy Criteria)**: e.g., tone, interpretation, phrasing, voicing.
2. For each evaluator, all FC and HFC scores were collected across players and pieces.
3. Mean Squared Error (MSE) was calculated for each criterion type per evaluator.
4. An average across all evaluators was also included.

**Summary**  
- Evaluators generally showed **lower MSE (i.e., more consistency)** for **HFC** criteria than for **FC**.
- Notably, **Yoo** exhibited high MSE in both FC and HFC, while **Lee** showed the lowest overall MSE, suggesting greater scoring consistency.
- The result implies that subjective criteria (HFC) may in practice produce more internally stable evaluations than expected.

**Visualization**  

![FC vs HFC MSE by Evaluator](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/2.%20%EA%B3%B5%EC%8B%9D%ED%99%94,%20%EB%B9%84%EA%B3%B5%EC%8B%9D%ED%99%94%20%EC%86%8D%EC%84%B1%20%EB%B3%84%20%EC%B0%A8%EC%9D%B4/output.png?raw=true)

---

## 3. Evaluator Style Profiling (PCA)

**Purpose**  
To explore individual evaluator styles by clustering their score behavior and visualizing patterns using Principal Component Analysis (PCA).

### 🔹 Step 1: Evaluator Clustering and PCA Projection

**Method**
1. All evaluation files were processed to calculate the average score of each evaluator for each performer.
2. Evaluators were clustered into 3 groups using **KMeans (k=3)**, based on their average scoring patterns.
3. All segment-level evaluation data were gathered, with each data point labeled according to the evaluator’s assigned cluster.
4. A **PCA (Principal Component Analysis)** was applied to reduce the high-dimensional score vectors to 2D.
5. The resulting 2D coordinates were plotted, colored by evaluator group:
   - Cluster 0: **Moderate**
   - Cluster 1: **Strict**
   - Cluster 2: **Lenient**

**Summary**
- The PCA projection revealed three distinguishable evaluator styles.
- The **Strict group** (orange) tends to cluster tightly in the center-right region, reflecting more conservative scoring.
- The **Lenient group** (green) spreads more broadly, often scoring higher across segments.
- The **Moderate group** (blue) occupies a middle ground, showing a mix of behavior.

**Visualization**

![PCA Evaluator Clustering](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/3.%20%ED%8F%89%EA%B0%80%EC%9E%90%EB%B3%84%20%ED%8F%89%EA%B0%80%20%EC%8A%A4%ED%83%80%EC%9D%BC%20%EB%B6%84%EC%84%9D/output.png?raw=true)

---

### 🔹 Step 2: Score Distribution Profiling

**Method**
1. All segment-level evaluation scores were collected from CSV files, excluding the `segment` column.
2. Each score was categorized into one of three bins:
   - **High (8–10)**
   - **Mid (6–7)**
   - **Low (0–5)**
3. For each evaluator, the percentage of scores falling into each bin was calculated.
4. The results were visualized using a stacked bar chart.

**Summary**
- Evaluator **Park** gave the most **High (8–10)** scores, while **Kim** showed a more balanced distribution.
- Evaluator **Yoo** had a notable portion of **Low (0–5)** scores, indicating a stricter evaluation tendency.
- This step complements Step 1 by highlighting each evaluator's **scoring tendencies and leniency levels**.

**Visualization**

![Score Distribution by Evaluator](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/3.%20%ED%8F%89%EA%B0%80%EC%9E%90%EB%B3%84%20%ED%8F%89%EA%B0%80%20%EC%8A%A4%ED%83%80%EC%9D%BC%20%EB%B6%84%EC%84%9D/%EC%BD%94%EB%93%9C2/score_distribution_by_evaluator.png?raw=true)

---

### 🔹 Step 3: Statistical Validation (Chi-squared Test)

**Method**
1. All evaluation scores were categorized into three bins: **High**, **Mid**, and **Low**.
2. A **contingency table** was created to count how many scores of each type were given by each evaluator.
3. A **Chi-squared (χ²) test for independence** was applied to assess whether score distribution depends on evaluator identity.
4. **Cramér’s V** was calculated to measure the effect size (strength of association).

**Result**
- **Chi-squared (χ²)**: 41,276.39  
- **p-value**: < 0.001 (0.0)  
- **Cramér’s V**: 0.373

**Summary**
- The very low p-value confirms a **statistically significant difference** in score distributions across evaluators.
- A **Cramér’s V of 0.373** indicates a **moderate association**, suggesting evaluator identity meaningfully influences scoring tendencies.
- This statistical step supports and strengthens the visual findings from Step 2.

---

## 4. Score Distribution Analysis

**Purpose**  
To understand the overall and individual evaluator tendencies in score assignment by examining detailed score distributions.

### 🔹 Step 1: Histogram & KDE Analysis of Score Distribution

**Method**
1. All evaluation scores across all evaluators, pieces, and performers were collected and flattened.
2. Non-numeric and out-of-range values were filtered out (valid range: 0–10).
3. Two visualizations were created:
   - A **histogram** showing the overall score frequency distribution across all evaluators.
   - A **KDE (Kernel Density Estimate)** plot comparing score distributions for each evaluator.

**Summary**
- The **overall score distribution** is right-skewed, with a clear peak around **8–10**, suggesting a general tendency toward higher scores.
- In the evaluator-wise KDE plot:
  - **Lee** and **Park** showed tighter distributions centered near the top of the scale.
  - **Kim** demonstrated a broader spread, indicating a more moderate scoring pattern.
  - **Yoo**'s curve was relatively flat, suggesting higher variation and possibly inconsistent leniency.

**Visualizations**

- **Evaluator-wise KDE Distribution**  
  ![Score Distribution by Evaluator](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/4.%20%ED%8F%89%EA%B0%80%EC%9E%90%EB%B3%84%20%EC%A0%90%EC%88%98%20%EB%B6%84%ED%8F%AC/score_distribution_by_evaluator_fixed.png?raw=true)

- **Overall Score Histogram**  
  ![Overall Score Distribution](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/4.%20%ED%8F%89%EA%B0%80%EC%9E%90%EB%B3%84%20%EC%A0%90%EC%88%98%20%EB%B6%84%ED%8F%AC/overall_score_distribution_fixed.png?raw=true)

---

### 🔹 Step 2: Evaluator Mean and Variability

**Method**
1. All evaluation scores were collected and preprocessed (removing non-numeric and out-of-range values).
2. For each evaluator, the **mean** and **standard deviation** of all scores were calculated.
3. A bar plot with **error bars (±1 std)** was created to visualize both central tendency and variability.

**Summary**
- Evaluators **Park** and **Lee** had the highest average scores (~7.7).
- **Kim** had the lowest mean score (5.51), indicating a stricter evaluation tendency.
- **Yoo** showed the largest score variability (std = 3.25), suggesting either inconsistency or the use of a broader dynamic range in scoring.

**Table: Average Score and Variability by Evaluator**

| Evaluator | Mean Score | Score Std Dev |
|-----------|------------|----------------|
| Kim       | 5.51       | 1.60           |
| Lee       | 7.70       | 1.82           |
| Park      | 7.72       | 1.90           |
| Yoo       | 7.46       | 3.25           |

**Visualization**

![Evaluator Score Scale](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/4.%20%ED%8F%89%EA%B0%80%EC%9E%90%EB%B3%84%20%EC%A0%90%EC%88%98%20%EB%B6%84%ED%8F%AC/%EC%BD%94%EB%93%9C2/output.png?raw=true)

---

## 5. Missing Value Analysis

**Purpose**  
To verify the completeness of evaluation data across all criteria by detecting any missing (NaN) values.

**Method**
1. For each evaluator, piece, and performer, all score files were scanned.
2. The `segment` column was excluded from analysis.
3. For each evaluation criterion, the **total number of entries** and the **number of missing values** were computed.
4. The **missing ratio (%)** was calculated as a percentage of total entries.

**Summary**
- No missing values were found in any evaluation criteria.
- The data integrity is excellent, with **0.0% missing ratio** across all 13 evaluation aspects.

**Table: Missing Value Summary by Evaluation Criteria**

| Criteria                         | Missing | Total | Missing Ratio (%) |
|----------------------------------|---------|--------|--------------------|
| Tone                             | 0       | 11400  | 0.0                |
| Legato                           | 0       | 11400  | 0.0                |
| Interpretation                   | 0       | 11400  | 0.0                |
| Phrasing                         | 0       | 11400  | 0.0                |
| Melody                           | 0       | 11400  | 0.0                |
| Expressiveness                   | 0       | 11400  | 0.0                |
| Musical Structure                | 0       | 11400  | 0.0                |
| Voicing                          | 0       | 11400  | 0.0                |
| Articulation (Length-related)    | 0       | 11400  | 0.0                |
| Rhythm                           | 0       | 11400  | 0.0                |
| Pitch Accuracy                   | 0       | 11400  | 0.0                |
| Dynamics                         | 0       | 11400  | 0.0                |
| Pedaling                         | 0       | 11400  | 0.0                |

---

## 6. Correlation Analysis of Evaluation Criteria

**Purpose**  
To examine how closely related the different evaluation criteria are, and to identify potential overlaps or redundancies in assessment dimensions.

**Method**
1. All evaluation score CSV files were loaded from all evaluators, pieces, and performers.
2. The `segment` column was excluded and all score columns were converted to numeric form.
3. Column headers were standardized into English for clarity.
4. A **Pearson correlation matrix** was computed across all 13 evaluation criteria.
5. A heatmap was generated to visualize the inter-criterion relationships.

**Summary**
- Most expressive and musicality-related criteria (e.g., **phrasing**, **melody**, **interpretation**, **form/structure**) show very strong correlations (**≥ 0.85**), suggesting evaluators perceive them similarly.
- More mechanical criteria like **note accuracy**, **dynamics**, and **pedaling** showed **lower correlations** with expressive features, indicating a more distinct evaluation dimension.
- **Pedaling** was the least correlated with most other criteria, while **phrasing** and **melody** were among the most interconnected.
- These findings may support dimensionality reduction or grouping of criteria in future evaluation rubric designs.

**Visualization**

![Correlation Matrix of Evaluation Criteria](https://github.com/dalabdgw/Research_and_Experimental_Results/blob/main/Piano%20Performance%20Evaluation/Jaemin%20Lee/music_evaluation_framework/alt/6.%20%ED%95%AD%EB%AA%A9%20%EA%B0%84%20%EC%83%81%EA%B4%80%EA%B4%80%EA%B3%84%20%EB%B6%84%EC%84%9D%20%EC%8B%A4%ED%97%98/output.png?raw=true)
