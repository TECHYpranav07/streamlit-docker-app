# 🚀 Streamlit Docker App

A simple Streamlit web application containerized using Docker.
This project demonstrates how to build, containerize, and run a Python web app using Docker.

---

## 📁 Project Structure

```
streamlit-docker-app
│
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

Open: http://localhost:8501

---

## 🐳 Run with Docker

Build image:

```bash
docker build -t streamlit-app .
```

Run container:

```bash
docker run -p 8501:8501 streamlit-app
```

Open: http://localhost:8501

---

## 🛠 Tech Stack

* Python
* Streamlit
* Docker

---

## 👨‍💻 Author

Pranav Gopal Karande
