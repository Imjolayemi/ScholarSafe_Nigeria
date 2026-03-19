# ScholarSafe Nigeria 🎓

**Student Dropout Risk Predictor** Developed as part of the **3MTT NextGen Cohort 4 Knowledge Showcase**, this project leverages Machine Learning to proactively identify Nigerian students at risk of dropping out. By analyzing demographic, academic, and socio-economic factors, it provides educators and policymakers with actionable insights to improve student retention.

-----

## 📋 Table of Contents

  - [Project Overview](https://www.google.com/search?q=%23project-overview)
  - [Key Features](https://www.google.com/search?q=%23key-features)
  - [Technology Stack](https://www.google.com/search?q=%23technology-stack)
  - [Project Structure](https://www.google.com/search?q=%23project-structure)
  - [Installation & Setup](https://www.google.com/search?q=%23installation--setup)
  - [Machine Learning Model](https://www.google.com/search?q=%23machine-learning-model)
  - [Author](https://www.google.com/search?q=%23author)

-----

## 📂 Project Overview

Nigeria faces significant challenges in student retention across various educational levels. **ScholarSafe Nigeria** is a data-driven tool designed for the Education pillar of the 3MTT program. The app predicts the probability of a student dropping out based on 27 distinct variables, including:

  * **Academic Performance:** Average test scores, score trends, and grade repetitions.
  * **Attendance:** Recent consecutive absences and overall attendance rate.
  * **Socio-Economic Factors:** Household income quintile, fee payment percentage, and distance to school.
  * **Vulnerability Indicators:** Early marriage risk, involvement in child labor, and household structure.

-----

## ✨ Key Features

  - **Bulk CSV Prediction:** Upload a batch of student records to generate risk scores for entire schools or districts.
  - **Single Student Analysis:** Use an interactive form to assess an individual student's risk profile.
  - **Risk Tier Classification:** Categorizes students into **Low**, **Medium**, or **High Risk** tiers with recommended actions.
  - **Interactive Visualizations:** Includes risk tier distribution charts and feature importance analysis.
  - **Custom UI:** A polished, "Nigeria-inspired" interface with theme-consistent styling.

-----

## 🛠 Technology Stack

  * **Language:** Python 3.14+
  * **Web Framework:** [Streamlit](https://www.google.com/search?q=https://streamlit.io/)
  * **Machine Learning:** Scikit-learn (Random Forest, Logistic Regression)
  * **Data Analysis:** Pandas, NumPy
  * **Visualization:** Matplotlib, Seaborn
  * **Model Serialization:** Pickle

-----

## 🏗 Project Structure

```text
scholarsafe_nigeria/
├── nigeria_dropout_predictor.ipynb  # Data exploration & model training
├── app.py                           # Streamlit web application
├── requirements.txt                 # Python dependencies
├── nigeria_dropout_model.pkl        # Trained ML model (serialized)
├── nigeria_student_dropout_dataset.csv # (Optional) Raw training data
└── .gitignore                       # Standard git exclusions
```

-----

## 🚀 Installation & Setup

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/imjolayemi/scholarsafe_nigeria.git
    cd scholarsafe_nigeria
    ```

2.  **Create and activate a virtual environment:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**

    ```bash
    streamlit run app.py
    ```

-----

## 🧠 Machine Learning Model

The model was trained on a synthetic dataset of 1,200 Nigerian student records.

  * **Evaluation:** Multiple models were compared, including Logistic Regression and Random Forest.
  * **Performance:** The **Logistic Regression** model was selected as the primary deployment model based on its cross-validation ROC-AUC score of approximately **0.827**.
  * **Feature Engineering:** Includes derived metrics like `vulnerability_index` and `academic_distress` to capture complex risk factors.

-----

## 👤 Author

  * **Name:** Jolayemi Nurudeen
  * **3MTT Fellow ID:** FE/23/1367021
  * **Track:** AI/ML - NextGen Cohort 4
  * **Project Link:** [Scholar Safe Nigeria](https://scholarsafenigeria-gznmreqmsp6mdi7zgrhv8y.streamlit.app/)
