# 🧠 Intelligent Medical Prediction & Web Dashboard

An end-to-end Healthcare IT system that integrates Data Engineering, Machine Learning (KNN & SMOTE), and web technologies (HTML, CSS, JavaScript, PHP) into a responsive dynamic dashboard for medical decision support.

## 🚀 Key Project Milestones

*   Data Lifecycle & Engineering: Processed a raw healthcare dataset of 30,000 patient records from Kaggle. Handled missing data points using statistically grounded imputation techniques (Median & Mode).
*   Class Imbalance Resolution: Successfully tackled severe target skewedness across 7 medical categories by employing SMOTE (Synthetic Minority Over-sampling Technique) to ensure computational fairness during training.
*   Model Optimization: Benchmarked multiple classifiers, ultimately deploying an optimized K-Neighbors Classifier (KNN) achieving a predictive validation accuracy of 70.6%.
*   Full-Stack Architecture: 
    *   Frontend: Designed a sleek, lightweight dark-themed UI with asynchronous JavaScript (Fetch API) to seamlessly catch model inputs, toggle responsive themes, and inject context-aware medical advices based on inference outputs without refreshing.
    *   Backend: Leveraged PHP as a lightweight pipeline extension to process asynchronous client payloads and compute real-time analytics.

## 📂 Repository Structure

*   index.html - The responsive frontend control layout.
*   style.css - Custom clean dark-themed dashboard typography.
*   predict.php - Secure backend gateway processing patient inference.
*   medical_model.pkl & scaler.pkl - Serialized weights and feature bounds.
*   medical_data_clean.csv - The engineered dataset resulting from Python cleaning.

---
*Disclaimer: This repository represents an engineering simulation for educational and portfolio demonstration purposes. It is not intended for true clinical diagnosis or regulatory medical evaluation.*
