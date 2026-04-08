# NBA Playoff Prediction App

An interactive machine learning application that predicts NBA playoff success based on a team’s regular-season performance.

**Live App:** *(https://nba-playoff-prediction-app-bpchbvvn5cxusqthojmx99.streamlit.app/)*

---

## Overview

This project analyzes NBA team performance from the **play-in era (2021–present)** to answer:

> *Given a team’s regular-season profile, how successful will it be in the playoffs?*

The app provides:
- Playoff qualification probability
- Round-by-round advancement probabilities
- Overall playoff success score
- Historical team comparisons

---

## Features

### Forward Prediction
Input a team’s profile and predict:
- Playoff qualification
- Probability of reaching each round
- Playoff success score
- Comparable historical teams

### Reverse Prediction
Select a playoff goal (e.g., Finals, Title) and see:
- Typical team profile needed to reach that level
- Average stats of similar teams

### Key Metrics Used
- Win Percentage
- Seed
- Points Per Game (PPG)
- Opponent Points Per Game (OPPG)
- Point Differential

---

## Machine Learning

### Models Used
- Random Forest Regressor → Playoff Success Score  
- Random Forest Classifiers → Round-based predictions  

### Targets
- Playoff qualification
- Second round
- Conference finals
- NBA finals
- Championship

### Additional Logic
- Nearest Neighbors model for **similar team comparisons**
- Multi-season dataset for improved generalization

---

## Dataset

- Covers NBA seasons from **2021–2025**
- Built by combining:
  - Regular season statistics
  - Playoff outcomes
- Custom-engineered features and labels

---

## Tech Stack

- Python
- Pandas
- Scikit-learn
- Streamlit

---

## Key Insights

- **Seed** is the most influential predictor of playoff success  
- Strong regular-season teams (high win %) consistently advance deeper  
- Point differential helps distinguish true contenders from average teams  

---
