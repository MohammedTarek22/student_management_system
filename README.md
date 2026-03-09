# Student Database Management System

## Project Description
This project is a **Student Management System** built using **Python, Streamlit, and MySQL**.  
The system allows administrators to manage student records and interact with a chatbot that retrieves information from the database.

The project follows **Object-Oriented Programming (OOP)** principles and is designed using a layered architecture.

---

# Features

## Authentication System
- User login
- User registration
- Admin role access control
- Password hashing using SHA-256
- Credentials stored in JSON files

## Student Management (Admin Only)
Admins can manage students through the system:

- Add new students
- Update student information
- Delete students
- View all students

All inputs are validated before saving to the database.

---

# Chatbot Interface

The system includes a simple chatbot that can retrieve student data from the database.

Supported commands include:

- Select all students
- Students above 3.7 GPA
- Students above 3.3 GPA

The chatbot uses a **DummyBotEngine**, which can be replaced later with an intelligent AI-based chatbot.

---

# Technologies Used

- Python
- Streamlit
- MySQL
- JSON
- Pandas

---

# Project Structure

```
project/
│
├── domain/           # Core entities (User, Student, Message...)
├── services/         # Business logic
├── infrastructure/   # Database and repositories
├── engines/          # Chatbot engines
├── ui/               # Login and registration pages
│
├── app.py            # Main application
├── database.py       # Database connection
```

---

# Database Setup

Create the database:

```sql
CREATE DATABASE student_db;
USE student_db;
```

Create the students table:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    age INT,
    grade FLOAT
);
```

---

# Installation

## 1. Clone the repository

```bash
git clone <repository_link>
cd project_folder
```

## 2. Create a virtual environment

```bash
python -m venv gen_ai_env
```

Activate the environment:

Windows
```bash
gen_ai_env\Scripts\activate
```

Linux / Mac
```bash
source gen_ai_env/bin/activate
```

---

## 3. Install dependencies

```bash
pip install streamlit mysql-connector-python pandas
```

---

# Running the Application

Run the Streamlit application:

```bash
streamlit run app.py
```

---

# Input Validation

The system ensures:

- Name must contain letters only
- Age must be greater than 0
- GPA must be between 0 and 4

Invalid inputs are rejected before being stored in the database.

---

# Future Improvements

- Integrate AI chatbot using LLMs
- Support CSV bulk student upload
- Improve chatbot natural language understanding

---

# Author

Mohammed Tarek