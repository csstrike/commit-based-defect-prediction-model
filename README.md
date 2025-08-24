# 🐞 commit-based-defect-prediction-model

This project builds a machine learning model to predict whether a commit is likely to be buggy or clean based on historical commit data.

It applies data preprocessing, feature engineering, and classification techniques to help improve software quality assurance.


📌 **Project Overview**

  1) Extract commit data (lines added, lines deleted, files changed, time of commit, keywords, etc.).

  2) Preprocess and scale numerical features using StandardScaler.

  3) Train a Logistic Regression model with class_weight="balanced" to handle data imbalance.

  4) Evaluate performance using Accuracy, Precision, Recall, and F1 Score.

  5) Compare train/test evaluation to check model generalization.


⚙️ **Tech Stack**

  - Python 3.x

  - Pandas, NumPy → Data handling

  - Matplotlib, Seaborn → Visualization

  - scikit-learn → Preprocessing, Logistic Regression, Metrics

  - statsmodels → Statistical insights
