# 🔐 Secure Coding Review and Vulnerability Assessment

## 📌 Project Overview

This project focuses on performing a secure coding review of a vulnerable Flask-based login application. The objective is to identify security weaknesses, analyze risks, provide remediation recommendations, and document findings using both manual inspection and static analysis techniques.

The project was completed as part of the **CodeAlpha Cyber Security Internship Program**.

---

## 🎯 Objectives

* Perform a secure coding review.
* Identify common security vulnerabilities.
* Use static analysis tools for vulnerability detection.
* Document findings and risk assessments.
* Recommend secure coding practices.
* Generate a security audit report.

---

## 🛠️ Technologies Used

* Python
* Flask
* SQLite
* HTML
* CSS
* Bandit (Static Analysis Tool)

---

## 📂 Project Structure

```text
Secure-Coding-Review/
│
├── app.py
├── create_db.py
├── users.db
├── requirements.txt
│
├── dashboard/
│   ├── dashboard.py
│   └── security_dashboard.png
│
├── reports/
│   ├── audit_report.md
│   └── bandit_report.txt
│
├── screenshots/
│   ├── login_page.png
│   ├── dashboard.png
│   └── bandit_scan.png
│
├── static/
│   └── style.css
│
└── templates/
    ├── login.html
    └── dashboard.html
```

---

## 🔍 Security Review Methodology

### Manual Code Review

The source code was manually inspected to identify:

* Authentication weaknesses
* Hardcoded credentials
* SQL Injection risks
* Debug configuration issues
* Input validation problems

### Static Analysis

Bandit was used to automatically scan Python source files and identify potential security vulnerabilities.

Command used:

```bash
python -m bandit -r .
```

---

## 🚨 Vulnerabilities Identified

### 1. Hardcoded Secret Key

**Severity:** Low

Description:
A secret key was directly embedded in the source code.

Recommendation:
Store secrets in environment variables.

---

### 2. SQL Injection

**Severity:** Medium

Description:
User input was directly inserted into SQL queries.

Recommendation:
Use parameterized queries.

---

### 3. Flask Debug Mode Enabled

**Severity:** High

Description:
Application executed with debug mode enabled.

Recommendation:
Disable debug mode in production environments.

---

## 📊 Risk Assessment

| Severity | Count |
| -------- | ----- |
| High     | 1     |
| Medium   | 1     |
| Low      | 1     |

---

## 📸 Project Screenshots

### Login Interface

* User Authentication Screen

### Security Dashboard

* Vulnerability Overview Dashboard

### Bandit Scan Results

* Static Analysis Findings

---

## 📋 Audit Deliverables

* Vulnerable Flask Application
* Manual Security Review
* Bandit Security Scan Report
* Security Audit Report
* Dashboard Visualization
* Risk Assessment Documentation

---

## ▶️ How to Run

### Clone Repository

```bash
git clone <repository-url>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Database

```bash
python create_db.py
```

### Run Application

```bash
python app.py
```
Open:
```
text
http://127.0.0.1:5000
```
---

## 📈 Learning Outcomes
* Secure Coding Principles
* Vulnerability Assessment
* Static Application Security Testing (SAST)
* Security Documentation
* Risk Analysis and Reporting
---

## 🏆 Internship Information
This project was developed and submitted as **Task 1 – Secure Coding Review** under the **CodeAlpha Cyber Security Internship Program**.
---

## 👨‍💻 Author
Ayush Kumar Dubey
Cyber Security Intern | Python Developer
CodeAlpha Internship Program
