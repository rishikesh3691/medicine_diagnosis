Medicine Diagnosing System

The Medicine Diagnosing System is a Flask-based machine learning web application that predicts possible behavioral disorders based on user-entered symptoms.  
It uses Natural Language Processing (TF-IDF) and Cosine Similarity to compare user symptoms with a dataset and display the most relevant disorder.

This project is developed for educational purposes to demonstrate the integration of Machine Learning with Web Development.

Project Overview

Many individuals lack immediate access to healthcare professionals. This system provides a preliminary, AI-assisted diagnosis by analyzing symptoms entered by the user. It also generates a downloadable PDF report and provides precautionary guidance.

This application is **not a replacement for professional medical advice**.

Features

- User Login & Signup (SQLite database)
- Secure session handling
- Symptom-based disorder prediction
- Similarity threshold filtering (avoids random predictions)
- Result page with precautions
- PDF diagnosis report download
- About & Contact pages
- Clean and responsive UI
- Dataset-driven predictions using NLP

Technologies Used

Backend
- Python
- Flask
- SQLite

Machine Learning / NLP
- Pandas
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity

Frontend
- HTML
- CSS

Other
- ReportLab (PDF generation)

Project Structure

MedicineDiagnosingSystem/
│
├── app.py
├── database.db
├── Behavioral_Disorders_TD-PCL_expanded.xlsx
│
├── templates/
│ ├── index.html
│ ├── signup.html
│ ├── home.html
│ ├── diagnosis.html
│ ├── result.html
│ ├── about.html
│ └── contact.html
│
└── README.md


---

How It Works

1. User signs up or logs in.
2. User enters symptoms on the diagnosis page.
3. TF-IDF converts symptoms into vectors.
4. Cosine similarity compares user input with dataset symptoms.
5. The disorder with highest similarity (above threshold) is selected.
6. Result page displays predicted disorder and precautions.
7. User can download a PDF report.



How to Run the Project

Install Dependencies
pip install flask pandas scikit-learn reportlab

Run the Application
python app.py

Open in Browser
Visit:
http://127.0.0.1:5000
