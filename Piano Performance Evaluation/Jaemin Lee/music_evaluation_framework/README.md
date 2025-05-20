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
