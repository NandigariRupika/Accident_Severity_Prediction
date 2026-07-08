# 🚦 Accident Severity Prediction

An AI-powered web application that predicts the severity of road accidents using Machine Learning/Deep Learning techniques. The project helps analyze accident-related factors and predicts accident severity to support road safety and decision-making.

---

## 📌 Features

- Predicts accident severity based on input parameters.
- User-friendly web interface.
- Machine Learning/Deep Learning model integration.
- Displays prediction results instantly.
- Django-based web application.
- MySQL database support.

---

## 🛠️ Technologies Used

### Backend
- Python
- Django

### Frontend
- HTML
- CSS
- JavaScript
- Bootstrap

### Database
- MySQL

### Machine Learning
- Scikit-learn
- Pandas
- NumPy

---

## 📂 Project Structure

```
Accident_Severity_Prediction/
│
├── manage.py
├── requirements.txt
├── README.md
├── static/
├── templates/
├── media/
├── model/
├── app/
└── db.sqlite3 / MySQL
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/rupika123/Accident_Severity_Prediction.git
```

### 2. Go to project directory

```bash
cd Accident_Severity_Prediction
```

### 3. Create virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL Database

Update the database settings inside

```
settings.py
```

Create a MySQL database before running the project.

### 7. Run migrations

```bash
python manage.py migrate
```

### 8. Start the server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

## 📊 Model

The prediction model is trained using accident-related features such as:

- Weather Condition
- Road Surface
- Light Condition
- Speed Limit
- Vehicle Type
- Junction Details
- Day of Week
- Time

The model predicts the accident severity category.

---

## 📷 Screenshots

Add screenshots here.

Example:

- Home Page
- Prediction Form
- Prediction Result

---

## 🎯 Future Enhancements

- Improve prediction accuracy
- Add real-time accident data
- Deploy on cloud platforms
- Interactive dashboard
- GIS/Map integration

---

## 👩‍💻 Author

**Nandigari Rupika**

LinkedIn:
https://www.linkedin.com/in/nandigari-rupika-53a718351/

GitHub:
https://github.com/NandigariRupika

---
## 📄 License

This project is developed for educational and research purposes.
