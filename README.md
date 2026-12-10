# 🎓 Student Management System

A console-based **Student Management System** developed using Python. This application helps manage student records, academic results, attendance, GPA calculations, and student statistics through an interactive command-line interface.

## 🚀 Project Overview

The Student Management System is designed to simplify student record management. It provides essential operations such as adding, viewing, searching, updating, and deleting student records.

It also includes academic performance calculations, attendance tracking, department filtering, sorting, and JSON-based data storage.

## ✨ Features

### 1. Student Management
- Add new student records.
- View all students.
- Search students by ID.
- Update student information.
- Delete student records.

### 2. Academic Management
- Manage student results.
- Calculate total marks and percentages.
- Calculate grades.
- Manage student attendance.
- Calculate GPA.

### 3. Additional Features
- Filter students by department.
- Sort students by name, GPA, age, and ID.
- View student statistics dashboard.
- Save and load student data using JSON.
- Input validation and error handling.

## 🛠️ Technologies Used

- Python 3
- JSON
- Python Standard Library
- Visual Studio Code

## 📂 Project Structure

```text
Student-Management-System/
│
├── student_management.py
├── README.md
├── Flowchart.webp
└── .gitignore
```

## ⚙️ Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Student-Management-System
```

### Step 3: Run the Program

```bash
python student_management.py
```

## 💾 Data Storage

This project uses Python's built-in JSON module to store student information.

- Student records are saved in `students.json`.
- Existing records can be loaded when the program starts.
- Users can manually save or load student data through the main menu.

## 🔐 Input Validation

The system validates:

- Student ID
- Age
- Semester
- GPA
- Marks
- Attendance
- Duplicate student IDs
- Invalid numeric inputs

It also handles common input and file-related errors.

## 📊 Project Flowchart

The following flowchart represents the overall workflow and main operations of the Student Management System.

![Student Management System Flowchart](Flowchart.webp)

## 🎯 Learning Objectives

This project demonstrates practical implementation of:

- Variables and Data Types
- Lists and Dictionaries
- Functions
- Loops and Conditional Statements
- Exception Handling
- File Handling
- JSON Data Storage
- Modular Programming
- Input Validation
- Basic Data Processing

## 👨‍💻 Author

**Muhammad Hamza Khan**
BS Computer Science
