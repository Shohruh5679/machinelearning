# Machine Learning Foundations

**Status: Experimental — introductory learning exercises.**

A collection of short Python scripts exploring classification and evaluation with scikit-learn and Pandas. These are small, self-contained examples rather than production models or benchmark results.

## Exercises

| Script | Data | Technique / output |
| --- | --- | --- |
| `iris_classification.py` | Built-in Iris dataset | Random Forest; held-out accuracy printed to the terminal. |
| `gaussian_naive_bayes.py` | Built-in Iris dataset | Gaussian Naive Bayes; classification report. |
| `confusion_matrix_demo.py` | Built-in Iris dataset | Random Forest; confusion matrix. |
| `spam_detection.py` | Four inline example messages | Binary CountVectorizer + Bernoulli Naive Bayes; toy accuracy. |
| `titanic_prediction.py` | Five inline synthetic rows | Random Forest example using passenger class and age. This is not the real Titanic dataset or a Kaggle result. |

**Used in the scripts:** Python, scikit-learn, and Pandas. `requirements.txt` also contains NumPy, Matplotlib, and Seaborn; their presence alone is not evidence of completed visualisation work.

## Run locally

```sh
python -m venv .venv
```

Activate `.venv` with `.venv\Scripts\Activate.ps1` on PowerShell or `source .venv/bin/activate` on Linux/macOS, then:

```sh
python -m pip install -r requirements.txt
python iris_classification.py
python gaussian_naive_bayes.py
python confusion_matrix_demo.py
python spam_detection.py
python titanic_prediction.py
```

Run from the repository root. The current scripts use built-in or inline data and need no external dataset download. Some estimators have no fixed random seed, so individual runs can differ.

## How to interpret the results

The spam and synthetic Titanic samples are too small to support useful generalisation claims. Printed metrics illustrate the API and split/evaluation process. There is no dedicated automated test suite or published model-evaluation report in this repository.

For a separate inference API example, see [Wine Classification API](https://github.com/Shohruh5679/wine-classifier-fastapi).

## Contributing

Keep each exercise runnable on its own. When adding a dataset, document its source, licence, split, and intended learning goal. Report metrics with their evaluation setup; do not present synthetic examples as real deployment evidence.

## O‘zbekcha

Scikit-learn va Pandas bilan klassifikatsiyani o‘rganish uchun qisqa Python mashqlari. Iris misollari haqiqiy built-in to‘plamdan foydalanadi; spam va Titanic misollaridagi ma’lumotlar juda kichik va sun’iy. Natijalarni tijoriy aniqlik yoki haqiqiy Titanic benchmarki sifatida talqin qilmang.
