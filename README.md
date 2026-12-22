<div align="center">

# 🌍 AI-Based Landslide Risk Prediction System

### Explore environmental factors with an interactive Streamlit app

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![scikit--learn](https://img.shields.io/badge/ML-scikit--learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Status](https://img.shields.io/badge/Status-Educational%20project-blueviolet)](#-important-limitations)

[🚀 Run the app](#-get-started) · [🧠 How it works](#-how-it-works) · [📊 Explore visualizations](#-explore-the-visualizations) · [⚠️ Limitations](#-important-limitations)

</div>

---

## 👋 The idea

A small, interactive machine-learning project exploring how environmental conditions relate to landslide risk in mountainous regions such as Gilgit-Baltistan, Pakistan. Enter environmental values in the Streamlit interface to see the model's classification: **Low**, **Medium**, or **High** risk.

> **Please note:** These are model-generated classifications for educational exploration—not official warnings or validated safety guidance.

## ✨ Explore the project

- 🎛️ Adjust temperature, humidity, precipitation, soil moisture, and elevation in the app.
- 🌲 Explore risk categories predicted by a Random Forest classifier.
- 📈 View the included charts for risk distribution and environmental patterns.
- 🧪 Inspect the dataset and Python scripts to see how the project is assembled.

## 🚀 Get started

```bash
git clone https://github.com/mazahirhussain876-boop/landslide-prediction-system.git
cd landslide-prediction-system
pip install pandas scikit-learn streamlit
streamlit run app.py
```

Streamlit will print a local URL to open in your browser. The app trains its model from the included dataset when it runs.

## 🧠 How it works

The project uses a **Random Forest Classifier** to map five environmental inputs to a landslide-risk category.

| Input | Unit |
|---|---|
| Temperature | °C |
| Humidity | % |
| Precipitation | mm |
| Soil moisture | % |
| Elevation | m |

The `model.py` script splits the data into training and testing sets (80/20), uses 100 estimators, and sets `random_state=42` for the evaluation split. It reports an accuracy score when run; no benchmark result is claimed here.

<details>
<summary>🔎 Peek at the repository layout</summary>

```text
landslide-prediction-system/
├── app.py
├── model.py
├── data_collection.py
├── graphs.py
├── regenerated_landslide_risk_dataset.csv
├── graph1_risk_distribution.png
├── graph2_rainfall_risk.png
├── graph3_elevation_risk.png
└── graph4_heatmap.png
```

</details>

## 📊 Explore the visualizations

<details open>
<summary>📍 Risk distribution</summary>

![Risk distribution chart](graph1_risk_distribution.png)

</details>

<details>
<summary>🌧️ Rainfall and risk</summary>

![Rainfall versus risk chart](graph2_rainfall_risk.png)

</details>

<details>
<summary>⛰️ Elevation and risk</summary>

![Elevation versus risk chart](graph3_elevation_risk.png)

</details>

<details>
<summary>🗺️ Risk analysis heatmap</summary>

![Risk analysis heatmap](graph4_heatmap.png)

</details>

## ⚠️ Important limitations

- Predictions depend on the quality and representativeness of the available dataset.
- Inputs are entered manually; the app does not use live weather or sensor feeds.
- The model is not validated as an operational landslide early-warning system.
- A low-risk prediction does **not** guarantee safety. Follow official local guidance and warnings.

This project is for educational and research purposes. It is not a substitute for professional geological assessment or official disaster-management advice.

## 🔭 Ideas for future work

- Connect to real-time weather data and historical landslide records.
- Explore geographic information systems and interactive risk maps.
- Improve model evaluation with more representative data and suitable metrics.
- Optimize model persistence and deployment.

## 👨‍💻 About

Created by **Mazahir Hussain**, a BS Artificial Intelligence student at Mirpur University of Science & Technology (MUST), Pakistan.

[GitHub profile](https://github.com/mazahirhussain876-boop) · [LinkedIn](https://www.linkedin.com/in/mazahir-hussain-798507366)

---

<div align="center">

⭐ If this educational project is useful or interesting, consider giving it a star.

[Back to top](#-ai-based-landslide-risk-prediction-system)

</div>
