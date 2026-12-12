# Explainable Heart Disease Prediction

This repo trains a model that predicts heart disease from routine
clinical measurements, then explains each prediction in plain words.

Heart disease is the leading cause of death in the United States.
A model that can show its reasons is easier for a doctor to trust,
and earlier detection saves lives. That is the US importance of this
work: transparent models for the condition that kills more Americans
than any other.

## What it does

- Loads the Cleveland heart disease data, 303 patients, public data
  from the UCI Machine Learning Repository
- Trains a random forest classifier
- Reports scores on a test set the model never saw in training
- Explains predictions with SHAP, so every prediction can be traced
  back to the inputs that drove it
- Explains one patient at a time in plain words

## Results

Measured by running `python src/train.py` on 8 December 2026.
Test set: 61 patients. Training set: 242 patients.

| Measure | Value |
|---|---|
| Accuracy | 0.89 |
| Precision | 0.82 |
| Recall | 0.96 |
| F1 | 0.89 |
| ROC AUC | 0.96 |

Confusion matrix on the test set:

|  | Predicted no disease | Predicted disease |
|---|---|---|
| Actual no disease | 27 | 6 |
| Actual disease | 1 | 27 |

The model caught 27 of 28 disease cases in the test set and missed 1.
It raised 6 false alarms out of 33 patients without disease.

Inputs that mattered most, by mean absolute SHAP value:

1. thal
2. major_vessels
3. chest_pain_type
4. oldpeak
5. max_heart_rate
6. exercise_angina
7. sex
8. slope

Plots are in `outputs/shap_summary.png` and
`outputs/shap_importance.png`. Full numbers are in
`outputs/metrics.json`.

## How to run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/train.py
python src/explain_patient.py 0
```

`explain_patient.py` takes a row number from the test set. It prints
the model probability and the five inputs that pushed the prediction
most, in plain words.

## Method

- Split: 80 percent training, 20 percent test, stratified, random
  seed 42
- Model: random forest, 300 trees, balanced class weights
- Explanations: SHAP TreeExplainer, mean absolute SHAP value for
  global importance, per patient SHAP values for single predictions

## Data

Cleveland heart disease data, UCI Machine Learning Repository,
303 rows, 14 columns. The target is binarized: 0 means no disease,
1 means disease. Missing values are filled with the column median.
See `data/README.md` for the source link. The data set is CC BY 4.0
(Janosi et al., 1989, https://doi.org/10.24432/C52P4X). The MIT
licence in this repo covers the code, not the data.

## Paper

This code is a fresh implementation written from the methods in:

Predicting Heart Disease with Machine Learning: A Comparative
Analysis of Multiple Models, IEEE ICERECT 2025.
https://doi.org/10.1109/ICERECT65215.2025.11379737

No code was copied from the paper or from any other source. All code
here was written from scratch for this repo.

## Limits

- Small public data set, 303 rows, from one clinic population. It is
  not a US patient sample, so results do not transfer directly to US
  patients.
- This is research code, not a medical device, and not for clinical
  use.
- The model can be wrong. It missed 1 of 28 disease cases in the
  test set, and 6 of its 33 disease predictions were false alarms.
