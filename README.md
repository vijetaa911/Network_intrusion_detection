
````markdown
# 🛡️ Network Intrusion Detection System

A machine learning-based Network Intrusion Detection System (NIDS) designed to detect and classify malicious network traffic.

This project uses machine learning techniques to analyze network traffic features and identify different types of network attacks. It includes a trained XGBoost-based detection system, a specialized model for slow attacks, prediction utilities, test datasets, and a Streamlit dashboard.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Objectives](#-objectives)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Machine Learning Approach](#-machine-learning-approach)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Models](#-models)
- [Dataset](#-dataset)
- [Data Processing](#-data-processing)
- [Installation](#-installation)
- [Running the Application](#-running-the-application)
- [Testing](#-testing)
- [Prediction Workflow](#-prediction-workflow)
- [Attack Categories](#-attack-categories)
- [Results](#-results)
- [Limitations](#-limitations)
- [Future Improvements](#-future-improvements)
- [Learning Outcomes](#-learning-outcomes)
- [Author](#-author)

---

## 🔎 Overview

Network Intrusion Detection Systems are used to identify suspicious or malicious activity in computer networks.

This project implements a machine learning-based approach to network intrusion detection. Network traffic is represented using multiple features, which are processed and passed through trained classification models.

The system is designed to:

1. Process network traffic data.
2. Prepare the required features.
3. Encode attack labels.
4. Use a trained machine learning model for prediction.
5. Detect benign and malicious traffic.
6. Classify different attack categories.
7. Provide prediction results through a web-based dashboard.

---

## 🎯 Problem Statement

Modern computer networks generate a large volume of network traffic. Monitoring this traffic manually is difficult and traditional rule-based detection systems may not be sufficient for detecting every type of suspicious activity.

The objective of this project is to develop a machine learning-based Network Intrusion Detection System that can automatically analyze network traffic and identify potential network attacks.

---

## 🎯 Objectives

The main objectives of this project are:

- Develop a machine learning-based Network Intrusion Detection System.
- Detect malicious network traffic.
- Classify network traffic into different attack categories.
- Handle class imbalance in network traffic data.
- Develop a specialized approach for slow attacks.
- Create reusable prediction utilities.
- Provide test datasets for system validation.
- Develop a web-based dashboard using Streamlit.
- Organize the project for future deployment and development.

---

## 🚀 Key Features

### 🔹 Intrusion Detection

The system analyzes network traffic and determines whether the traffic belongs to a benign or attack category.

### 🔹 Attack Classification

The system goes beyond simple binary detection by classifying traffic into different attack categories.

### 🔹 XGBoost-Based Detection

The main detection model is based on XGBoost and is trained using balanced network traffic data.

### 🔹 Slow Attack Specialist

A separate specialist model is included to handle slow attack traffic.

### 🔹 Prediction Utility

Reusable prediction functionality is provided through:

`utils/predict.py`

### 🔹 Batch Testing

Multiple network traffic records can be tested using the batch testing utility.

### 🔹 Test Data Generation

The project includes a utility for generating a small test dataset.

### 🔹 Streamlit Dashboard

A web-based interface is included for interacting with the intrusion detection system.

---

## 🏗️ System Architecture

```text
                    ┌──────────────────────┐
                    │   Network Traffic    │
                    │        Data          │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Data Preprocessing   │
                    │ & Feature Handling   │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Label Encoding    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Main XGBoost Model   │
                    └──────────┬───────────┘
                               │
                     ┌─────────┴─────────┐
                     │                   │
                     ▼                   ▼
              BENIGN TRAFFIC       ATTACK TRAFFIC
                                         │
                                         ▼
                              ┌──────────────────────┐
                              │ Slow Attack          │
                              │ Specialist Model     │
                              └──────────┬───────────┘
                                         │
                                         ▼
                              ┌──────────────────────┐
                              │ Attack Classification│
                              └──────────┬───────────┘
                                         │
                                         ▼
                              ┌──────────────────────┐
                              │   Final Prediction   │
                              └──────────────────────┘
````

---

## 🧠 Machine Learning Approach

The project uses supervised machine learning for network traffic classification.

The overall workflow is:

```text
Network Traffic Dataset
          ↓
Data Understanding
          ↓
Data Preprocessing
          ↓
Feature Preparation
          ↓
Class Balancing
          ↓
Model Training
          ↓
Model Evaluation
          ↓
Model Serialization
          ↓
Prediction
```

### Main Model

The primary classification model used in the project is:

**XGBoost**

The trained model is stored as:

`models/main_balanced_xgb.pkl`

### Specialist Model

A separate model is included for slow attack detection:

`models/slow_attack_specialist.pkl`

---

## 📂 Project Structure

```text
NETWORK_INTRUSION-DETECTION/
│
├── app/
│   └── app.py
│
├── data/
│   ├── ids_100_test.csv
│   ├── ids_dashboard_test.csv
│   └── ids_test_sample.csv
│
├── models/
│   ├── label_encoder.pkl
│   ├── main_balanced_xgb.pkl
│   ├── slow_attack_specialist.pkl
│   └── specialist_encoder.pkl
│
├── notebooks/
│   └── data_understanding.ipynb
│
├── utils/
│   ├── create_100_test.py
│   ├── predict.py
│   └── test_batch.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

### Programming Language

* Python

### Machine Learning

* XGBoost
* Scikit-learn

### Data Processing

* Pandas
* NumPy

### Development and Analysis

* Jupyter Notebook

### Web Application

* Streamlit

### Version Control

* Git
* GitHub

---

## 📊 Dataset

The project was developed using network traffic data containing both benign and malicious network traffic.

The dataset contains multiple network traffic features that can be used to identify different types of network activity.

Example traffic categories include:

* BENIGN
* DDoS
* PortScan
* DoS GoldenEye
* DoS Hulk
* DoS Slowhttptest
* DoS slowloris
* Heartbleed

The project also addresses the issue of class imbalance during model development.

---

## 🔄 Data Processing

The general data processing pipeline includes:

```text
Raw Network Traffic
        ↓
Data Cleaning
        ↓
Feature Selection
        ↓
Handling Data Issues
        ↓
Class Balancing
        ↓
Label Encoding
        ↓
Model Training
```

The trained encoders are stored in the `models` directory so that the same encoding process can be used during prediction.

---

## 🤖 Model Files

### Main XGBoost Model

```text
models/main_balanced_xgb.pkl
```

The main trained XGBoost model used for network traffic classification.

### Slow Attack Specialist

```text
models/slow_attack_specialist.pkl
```

A specialized model used for slow attack detection.

### Main Label Encoder

```text
models/label_encoder.pkl
```

Used to encode and decode the main attack labels.

### Specialist Encoder

```text
models/specialist_encoder.pkl
```

Used for the labels associated with the specialist model.

---

## 💻 Installation

### 1. Clone the Repository

Clone this repository from GitHub and navigate into the project directory.

```bash
git clone <repository-url>
cd Network_intrusion_detection
```

### 2. Create a Virtual Environment

For Windows:

```bash
python -m venv venv
```

Activate the environment:

```bash
venv\Scripts\activate
```

For Linux/macOS:

```bash
python3 -m venv venv
```

Activate the environment:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

The project includes a Streamlit dashboard.

Run the application from the project root directory:

```bash
streamlit run app/app.py
```

After running the command, Streamlit will provide a local URL in the terminal.

Open that URL in your browser to access the dashboard.

---

## 🧪 Testing

The project includes multiple test datasets:

```text
data/ids_100_test.csv
data/ids_dashboard_test.csv
data/ids_test_sample.csv
```

These datasets can be used to validate the prediction system and dashboard.

### Test Dataset Generation

The following utility is available for creating a small test dataset:

```text
utils/create_100_test.py
```

### Batch Testing

Batch prediction functionality is available through:

```text
utils/test_batch.py
```

### Individual Prediction

Prediction functionality is implemented in:

```text
utils/predict.py
```

---

## 🔮 Prediction Workflow

The prediction system follows this general workflow:

```text
Input Network Traffic
          ↓
Feature Preparation
          ↓
Label / Feature Encoding
          ↓
Main XGBoost Model
          ↓
Initial Prediction
          ↓
Attack Classification
          ↓
Slow Attack Specialist
          ↓
Final Prediction
```

The prediction utilities allow the trained models to be reused without retraining them.

---

## ⚔️ Attack Categories

The network traffic data used during development contains multiple types of network activity.

Examples include:

### Normal Traffic

* BENIGN

### Denial-of-Service Attacks

* DoS GoldenEye
* DoS Hulk
* DoS Slowhttptest
* DoS slowloris

### Other Attacks

* DDoS
* PortScan
* Heartbleed

The exact classes available during prediction depend on the trained model and encoded labels.

---

## 📈 Results

The project was evaluated using standard machine learning evaluation techniques.

The evaluation process included:

* Accuracy
* Precision
* Recall
* F1-score
* Confusion Matrix
* Feature Importance

During development, the trained model achieved high classification performance on the evaluated test data.

However, benchmark dataset performance should not be interpreted as guaranteed real-world performance. Network traffic encountered in a real environment can differ significantly from the training data.

---

## 🔐 Security Considerations

This project is intended primarily for educational and research purposes.

A machine learning-based IDS should not be considered a complete replacement for other network security mechanisms.

A production-ready system would require additional security measures such as:

* Secure network traffic collection
* Real-time monitoring
* Alert management
* False-positive analysis
* Continuous model evaluation
* Model retraining
* Secure logging
* Monitoring of previously unseen attacks

---

## ⚠️ Limitations

The current implementation has some limitations:

* The current system primarily works with prepared network traffic datasets.
* It does not yet provide complete live network packet monitoring.
* Model performance may decrease on network traffic that differs significantly from the training data.
* Imbalanced attack classes can affect minority-class detection.
* Real-world deployment would require additional validation.
* A production IDS would require continuous monitoring and model maintenance.

---

## 🚀 Future Improvements

The project can be extended in several ways.

### 🌐 Real-Time Network Monitoring

Integrate live network traffic and packet capture so that the IDS can monitor network activity continuously.

### 🚨 Real-Time Alerts

Generate alerts whenever suspicious network traffic is detected.

### 📊 Advanced Dashboard

Add:

* Real-time traffic statistics
* Attack distribution charts
* Prediction history
* Attack severity indicators
* Detection trends
* Network monitoring information

### ☁️ Cloud Deployment

Deploy the application and prediction service to a cloud environment.

### 🔄 Continuous Learning

Implement a system for periodically retraining the model using newly collected network traffic.

### 🧠 Advanced Machine Learning

Experiment with additional models such as:

* Random Forest
* LightGBM
* Neural Networks
* Deep Learning
* Ensemble Models

### 🔍 Explainable AI

Integrate explainability techniques to help understand why a particular network flow was classified as malicious.

---

## 📚 Learning Outcomes

This project provided practical experience with:

* Network Intrusion Detection
* Network Security
* Network Traffic Classification
* Machine Learning
* XGBoost
* Scikit-learn
* Data Preprocessing
* Class Imbalance
* Label Encoding
* Model Evaluation
* Feature Importance
* Model Serialization
* Batch Prediction
* Streamlit
* Git
* GitHub
* Machine Learning Project Organization

---

## 🔭 Future Vision

The long-term goal is to evolve the current system from an offline machine learning classifier into a more complete security monitoring platform.

```text
Current System
      ↓
Network Traffic Classification
      ↓
Streamlit Dashboard
      ↓
Real-Time Packet Capture
      ↓
Real-Time Intrusion Detection
      ↓
Alert Generation
      ↓
Security Monitoring Dashboard
      ↓
Cloud Deployment
```

---

## 👩‍💻 Author

### Vijeta K

Computer Science Engineering
SDMCET Dharwad

GitHub: vijetaa911

---

## ⭐ Project Status

**Status: Completed initial machine learning implementation and GitHub integration.**

The project is actively structured for future improvements such as real-time monitoring, advanced visualization, deployment, and security alerting.

---

## 📌 Disclaimer

This project is developed for academic, educational, and research purposes. It should not be considered a production-ready cybersecurity solution without further testing, validation, security hardening, and real-world network evaluation.


