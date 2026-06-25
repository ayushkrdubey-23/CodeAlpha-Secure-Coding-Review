# Secure Coding Review Report

## 1. Introduction

This project performs a secure coding review of a Python Flask Login System. The objective is to identify security vulnerabilities, assess risks, and recommend remediation techniques.

---

## 2. Application Overview

Application Name: Secure Coding Review Login System

Technology Stack:

* Python
* Flask
* SQLite

Purpose:
A simple login application used to demonstrate security vulnerabilities and secure coding practices.

---

## 3. Audit Methodology

The following methods were used:

1. Manual Code Review
2. Static Security Analysis using Bandit
3. Vulnerability Assessment
4. Risk Classification

---

## 4. Security Findings

### Finding F1: Hardcoded Secret Key

Severity: Low

Location:
app.py

Description:
A hardcoded secret key was found in the application source code.

Impact:
Potential session manipulation and cookie tampering.

Recommendation:
Store secret keys in environment variables.

---

### Finding F2: SQL Injection

Severity: Medium

Location:
app.py

Description:
User input is directly inserted into SQL queries.

Impact:
Authentication bypass and database compromise.

Recommendation:
Use parameterized queries.

---

### Finding F3: Flask Debug Mode Enabled

Severity: High

Location:
app.py

Description:
The application is executed using debug=True.

Impact:
Sensitive information disclosure and possible code execution.

Recommendation:
Disable debug mode in production.

---

## 5. Risk Assessment

| Severity | Count |
| -------- | ----- |
| High     | 1     |
| Medium   | 1     |
| Low      | 1     |

---

## 6. Recommendations

* Use parameterized SQL queries.
* Disable debug mode.
* Store secrets securely.
* Implement password hashing.
* Validate user inputs.
* Follow OWASP Secure Coding Practices.

---

## 7. Conclusion

The security review identified three significant security concerns. Implementing the recommended fixes will improve the overall security posture of the application and reduce potential attack vectors.

