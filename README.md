**Live app:** https://student-performance-meenu.streamlit.app
# Student Performance Analysis

Exploring which factors are linked to students' final grades, using Python.

## Dataset
UCI Student Performance dataset (Portuguese class): 649 real, anonymised student records with 33 columns. Grades are out of 20, and the pass mark is 10.

## Questions
1. Does more study time go with higher final grades?
2. Do past failures affect final grades?
3. Do absences matter?

## Tools
Python, pandas, matplotlib, Google Colab

## Key findings
- Students who studied more tended to score higher (correlation 0.25), but the gain levels off after study time 2.
- Past failures were the strongest factor of the three (correlation -0.39). Students with no past failures averaged 12.5 out of 20, versus about 8 to 9 for those with any.
- Absences showed almost no relationship with final grade (correlation -0.09).
- Earlier-period grades were by far the best predictors of the final grade (G1: 0.83, G2: 0.92), much stronger than study time, absences or past failures.

## Limitations
- These are correlations, not proof of cause.
- The data comes from two Portuguese schools, so the results may not apply to other students.
- Few students have 2 or 3 past failures, so differences between those groups are unreliable.

## Files
- `Student-performance-analysis` notebook: the full code and charts

