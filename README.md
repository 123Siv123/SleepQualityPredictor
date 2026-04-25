# 🌙 Sleep Quality Predictor

A Machine Learning-based web application that predicts sleep quality based on user lifestyle inputs and provides personalized suggestions.

---

## 📌 Project Overview

The Sleep Quality Predictor is designed to analyze factors such as sleep duration, stress level, exercise, and screen time to determine the user's sleep quality. The system provides real-time predictions along with actionable insights to help improve sleep habits.

---

## 🚀 Features

- 🎚️ Interactive UI (sliders, buttons, time inputs)
- 🔮 Real-time sleep quality prediction (Good / Average / Poor)
- ⭐ Sleep Score (out of 100)
- 💡 Personalized suggestions
- 📊 Progress tracking with graph (Chart.js)
- 🌙 Beautiful dark-themed UI
- ⚡ Fast and responsive system

---

## 🛠️ Tech Stack

| Component | Technology |
|----------|-----------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python (Flask) |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Visualization | Chart.js |

---

## 📂 Project Structure
SleepPredictor/
│
├── backend/
│ ├── app.py
│ ├── model.py
│ └── sleep.csv
│
├── frontend/
│ ├── index.html
│ ├── welcome.html
│ └── style.css
│
└── README.md


---

## ▶️ How to Run

### 1️⃣ Start Backend

```bash
cd backend
python app.py
2️⃣ Open Frontend

Open in browser:

http://127.0.0.1:5500/frontend/welcome.html

(Use Live Server in VS Code)

📊 Output
Sleep Quality Prediction
Sleep Score
Suggestions for improvement
Graph showing sleep trends
⚠️ Limitations
Depends on dataset quality
Limited input features
No real-time wearable data
General prediction (not medical advice)
🌍 Future Enhancements
Integration with wearable devices
Mobile app version
Advanced ML models
Personalized health tracking
👩‍💻 Author

Sivanya S
B.Tech Artificial Intelligence and Data Science

🎯 Conclusion

This project demonstrates the practical implementation of machine learning in healthcare by providing an intelligent system to analyze and improve sleep quality.