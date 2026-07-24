# Refugee Case Management System

## Overview

The Refugee Case Management System is a Python object-oriented application designed to help manage refugees, staff members, and service requests.

This project was developed to practice Object-Oriented Programming (OOP) concepts including inheritance, encapsulation, properties, validation, and class relationships.

---

## Features

- Create and manage refugee profiles
- Create and manage staff profiles
- Submit service requests
- Update service requests
- Cancel pending requests
- Track request status
- Manage refugee vulnerabilities
- Generate system reports

---

## Technologies

- Python 3
- Object-Oriented Programming (OOP)

---

## Project Structure

```
project/
│
├── person.py
├── refugee.py
├── staff.py
├── service_request.py
├── management_system.py
├── main.py
└── README.md
```

---

## Classes

### Person

Base abstract class containing common information:

- Person ID
- Full name
- Date of birth
- Citizenship
- Email
- Phone number

---

### Refugee

Inherits from Person.

Additional features:

- Manage vulnerabilities

---

### Staff

Inherits from Person.

Additional features:

- Position
- Branch

---

### ServiceRequest

Represents a refugee service request.

Includes:

- Request ID
- Service type
- Request urgency
- Status
- Creation date
- Last updated time

---

### ManagementSystem

Responsible for:

- Managing refugees
- Managing staff
- Managing service requests
- Updating request status
- Assigning staff
- Generating reports

---

## Learning Objectives

This project was created to practice:

- Classes and Objects
- Inheritance
- Encapsulation
- Properties
- Data validation
- Clean Code
- Software Design Principles
- Python Best Practices

---

## Future Improvements

- JSON data storage
- SQLite database integration
- Authentication system
- Command-line interface
- Graphical User Interface (GUI)

---

## Author

Developed as a personal learning project while studying Python and Object-Oriented Programming.