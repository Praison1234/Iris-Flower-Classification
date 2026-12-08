# Iris Flower Classification Using Machine Learning

## Project Overview

This project uses machine learning to classify Iris flowers into three species based on their physical measurements.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Logistic Regression
- VS Code

## Dataset

The Iris dataset contains 150 flower samples with four features:

- Sepal length
- Sepal width
- Petal length
- Petal width

The three flower species are:

- Setosa
- Versicolor
- Virginica

## Machine Learning Workflow

1. Load the Iris dataset.
2. Explore and understand the data.
3. Separate features and labels.
4. Split the dataset into training and testing sets.
5. Standardize the input features.
6. Train the Logistic Regression model.
7. Evaluate model accuracy.
8. Predict flower species using input measurements.

## Model Performance

| Metric | Result |
|---|---|
| Algorithm | Logistic Regression |
| Total Samples | 150 |
| Training Samples | 120 |
| Testing Samples | 30 |
| Correct Predictions | 28 |
| Incorrect Predictions | 2 |
| Test Accuracy | 93.33% |

## Sample Prediction

Input measurements:

- Sepal length: 5.1 cm
- Sepal width: 3.5 cm
- Petal length: 1.4 cm
- Petal width: 0.2 cm

Predicted species: Setosa

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## Limitations

The model is evaluated using only 30 testing samples.
The sample prediction uses measurements from the original dataset.

## Future Improvements

- Add data visualization.
- Compare multiple machine learning algorithms.
- Accept user input for flower prediction.
- Develop a web-based user interface.

## Conclusion

This project demonstrates the fundamentals of supervised machine learning, data preprocessing, classification, model evaluation and prediction.
