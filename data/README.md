# Data

The file `heart_cleveland.csv` is the Cleveland heart disease data from
the UCI Machine Learning Repository, a public data set for research use.

Source: https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data

It has 303 rows and 14 columns. The last column is the target. A value
of 0 means no heart disease. Values 1 to 4 mean heart disease was
present at different levels. This repo turns the target into a yes or
no label, 0 for no disease and 1 for disease.

Missing values in the file are marked with a question mark. The loader
in `src/data.py` fills them with the median of the column.

## Licence and citation

The code in this repo is MIT licensed (see `../LICENSE`). The data set
is not covered by that licence. The Heart Disease data set is licensed
under Creative Commons Attribution 4.0 International (CC BY 4.0):
https://creativecommons.org/licenses/by/4.0/

Cite it as: Janosi, A., Steinbrunn, W., Pfisterer, M., and Detrano, R.
(1989). Heart Disease [Data set]. UCI Machine Learning Repository.
https://doi.org/10.24432/C52P4X

Changes made here: the target was recoded to a yes or no label, as
described above. Missing values are filled at load time, not in the
file.
