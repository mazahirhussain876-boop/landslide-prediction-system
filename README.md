# 🌍 AI-Based Landslide Risk Prediction System

### Machine Learning | Random Forest | Python | Streamlit

An interactive Machine Learning application designed to classify landslide risk levels using environmental and weather-related parameters. The project explores the relationship between temperature, humidity, precipitation, soil moisture, and elevation to predict potential landslide risk in the context of Gilgit-Baltistan, Pakistan.

---

## 📌 Project Overview

Landslides are a significant natural hazard in mountainous regions such as Gilgit-Baltistan. Environmental conditions, including heavy rainfall, soil moisture, and elevation, can contribute to landslide risk.

This project uses a Random Forest Classifier to analyze environmental data and classify potential landslide risk into three categories:

- 🟢 Low Risk
- 🟡 Medium Risk
- 🔴 High Risk

The system provides an interactive web interface built with Streamlit, allowing users to enter environmental values and receive a model-generated risk classification.

## 🎯 Project Objectives

- Explore Machine Learning applications in landslide risk prediction.
- Analyze environmental factors associated with landslide risk.
- Implement a Random Forest classification model.
- Develop an interactive prediction interface using Streamlit.
- Visualize environmental risk patterns and distributions.
- Explore AI applications for disaster risk reduction.

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data loading and processing |
| Scikit-learn | Machine Learning model |
| Random Forest | Classification algorithm |
| Streamlit | Interactive web application |
| Matplotlib / Seaborn | Data visualization (if used in graph generation) |
| CSV | Dataset storage |

## 🧠 Machine Learning Methodology

The project uses a Random Forest Classifier with 100 estimators.

### Input Features

The model uses five environmental parameters:

1. Temperature (°C)
2. Humidity (%)
3. Precipitation (mm)
4. Soil Moisture (%)
5. Elevation (m)

### Target Variable

`Landslide Risk Prediction`

### Model Training

The model development process includes:

1. Loading the dataset using Pandas.
2. Selecting environmental input features.
3. Separating input variables and target labels.
4. Splitting the dataset into training and testing sets.
5. Training a Random Forest Classifier.
6. Evaluating predictions using Accuracy Score.

**Training Configuration:**
- Algorithm: Random Forest Classifier
- Number of estimators: 100
- Training data: 80%
- Testing data: 20%
- Random state: 42 (for the evaluation split in model.py)

## 💻 Application Features

- Interactive environmental input sliders.
- Temperature selection.
- Humidity selection.
- Precipitation selection.
- Soil moisture selection.
- Elevation selection.
- Machine Learning-based risk classification.
- Risk-level notifications.
- Simple and interactive Streamlit interface.

### Prediction Categories

| Prediction | Application Message |
|---|---|
| High | High Risk — Landslide likely! |
| Medium | Medium Risk — Stay alert! |
| Low | Low Risk — Model classified low risk |

## 📊 Data Visualization

The project includes the following visualization files:

### 1. Risk Distribution
![Risk Distribution](graph1_risk_distribution.png)

### 2. Rainfall vs Risk Analysis
![Rainfall Risk](graph2_rainfall_risk.png)

### 3. Elevation vs Risk Analysis
![Elevation Risk](graph3_elevation_risk.png)

### 4. Risk Analysis Heatmap
![Risk Heatmap](graph4_heatmap.png)

## 📁 Project Structure

```text
landslide-prediction-system/
│
├── app.py
├── model.py
├── data_collection.py
├── graphs.py
│
├── regenerated_landslide_risk_dataset.csv
│
├── graph1_risk_distribution.png
├── graph2_rainfall_risk.png
├── graph3_elevation_risk.png
├── graph4_heatmap.png
│
└── README.md
```

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/mazahirhussain876-boop/landslide-prediction-system.git
```

### Step 2: Navigate to the Project Directory

```bash
cd landslide-prediction-system
```

### Step 3: Install Dependencies

```bash
pip install pandas scikit-learn streamlit
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔬 Model Evaluation

The separate `model.py` script evaluates the classifier using:

- Train-test split
- Accuracy Score

The actual accuracy percentage should be obtained by running `model.py` on the included dataset. No numerical performance result is claimed here.

## ⚠️ Limitations

- Predictions depend on the quality and representativeness of the available dataset.
- The application uses manually entered environmental values rather than live weather or sensor data.
- The model is trained from the dataset when the Streamlit application runs.
- The model has not been established as a validated operational landslide early-warning system.
- A low-risk prediction does not guarantee safety.

This project is intended for educational and research purposes, not as a replacement for official disaster-management warnings or professional geological assessments.

## 🚀 Future Improvements

- Integration with real-time weather APIs.
- Incorporation of historical landslide records.
- Geographic information system (GIS) integration.
- More comprehensive model evaluation.
- Model persistence and optimized deployment.
- Interactive risk maps for mountainous regions.
- Integration with additional environmental and geological parameters.

## 🎓 Academic & Research Focus

This project explores the application of Artificial Intelligence and Machine Learning to environmental risk analysis, with particular interest in landslide-prone mountainous regions of Gilgit-Baltistan, Pakistan.

It reflects an interest in using intelligent systems to support disaster risk reduction and future early-warning research.

## 👨‍💻 Author

**Mazahir Hussain**

BS Artificial Intelligence Student  
Mirpur University of Science & Technology (MUST), Pakistan

GitHub: [@mazahirhussain876-boop](https://github.com/mazahirhussain876-boop)

LinkedIn: [Add your LinkedIn profile URL](https://www.linkedin.com/in/mazahir-hussain-798507366).

---

⭐ If you find this project interesting, consider giving it a star!

**Turning ideas into intelligent solutions through Artificial Intelligence.**
