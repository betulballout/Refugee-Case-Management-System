# Refugee Case Management System

## Overview

The Refugee Case Management System is a Python object-oriented application designed to manage refugees, staff members, and service requests.

The project was developed as a hands-on exercise to strengthen Object-Oriented Programming (OOP) skills by applying concepts such as inheritance, encapsulation, validation, object relationships, and data persistence using JSON.

---

## Features

- Create and manage refugee profiles
- Create and manage staff profiles
- Submit service requests
- Update service request status
- Cancel pending requests
- Assign staff members to service requests
- Track refugee vulnerabilities
- Generate system reports
- Save all application data to a JSON file
- Load previously saved data from a JSON file
- Restore relationships between refugees, staff, and service requests

---

## Technologies

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- File Handling

---

## Project Structure

```text
project/
│
├── person.py
├── refugee.py
├── staff.py
├── service_request.py
├── management_system.py
├── main.py
├── data.json          # Generated after saving data
└── README.md
```

---

## Classes

### Person

Base class containing common information for all people in the system.

Attributes include:

- Person ID
- Full name
- Date of birth
- Citizenship
- Email address
- Phone number

---

### Refugee

Inherits from `Person`.

Additional features:

- Manage refugee vulnerabilities

---

### Staff

Inherits from `Person`.

Additional features:

- Position
- Branch

---

### ServiceRequest

Represents a service request submitted by a refugee.

Attributes include:

- Request ID
- Refugee
- Assigned staff member
- Service type
- Request urgency
- Request status
- Creation date
- Last updated timestamp

---

### ManagementSystem

Coordinates all system operations, including:

- Managing refugees
- Managing staff
- Managing service requests
- Assigning staff to requests
- Updating request status
- Generating reports
- Saving system data to JSON
- Loading system data from JSON

---

## JSON Persistence

The system supports persistent storage using JSON.

Application data can be saved and restored while preserving:

- Refugee records
- Staff records
- Service requests
- Relationships between objects
- Dates and timestamps

---

## Learning Objectives

This project was created to practice:

- Object-Oriented Programming
- Classes and Objects
- Inheritance
- Encapsulation
- Properties
- Data Validation
- File Handling
- JSON Serialization
- JSON Deserialization
- Object Persistence
- Clean Code Principles
- Software Design
- Python Best Practices

---

## Future Improvements

- SQLite database integration
- Search and filtering functionality
- Authentication and user roles
- Command-line interface (CLI)
- Graphical User Interface (GUI)
- Unit testing
- Logging and error handling

---

## What I Learned

Through building this project, I gained practical experience with:

- Designing applications using Object-Oriented Programming
- Managing relationships between multiple classes
- Working with dictionaries and lists to organise application data
- Converting Python objects into JSON format
- Restoring Python objects from JSON data
- Handling `date` and `datetime` objects during serialization
- Using Git and GitHub to track project development

---

## Author

Developed as a personal learning project while studying Python, Object-Oriented Programming, and software development best practices.