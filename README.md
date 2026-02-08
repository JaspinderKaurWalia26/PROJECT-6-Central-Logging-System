# Central Logging System

## Project Overview
This project implements a Central Logging System using Python’s built-in logging module.
It provides a reusable and standardized logging configuration that can be imported into multiple applications, replacing print statements with structured logging suitable for production environments.

---
## What Does This Project Do?
- Creates a centralized logging configuration for Python applications
- Supports multiple log levels 
- Writes logs to both console and log files
- Implements log file rotation to control file size
- Uses a custom log format for better readability
- Allows easy reuse of logging configuration in other projects
---

##  Technologies Used
- Python 3
- logging module
- logging.handlers (RotatingFileHandler)
- os module
---

## Project Structure

```
CENTRAL_LOGGING_SYSTEM/
│
├── logs/
│   └── application.log        # Auto-generated log file
│
├── src/
│   └── central_logging/
│       ├── __init__.py        # Makes package importable
│       ├── logging_config.py # Central reusable logging config
│       └── main.py            # Entry point 
│
└── README.md # project documentation

```

## How to Run
### 1. Clone the repository
```
git clone https://github.com/JaspinderKaurWalia26/PROJECT-6-Central-Logging-System.git
cd PROJECT-6-Central-Logging-System
```
### 2. Create a virtual environment (optional)
```
python -m venv venv
```
### 3. Activate the virtual environment
- Windows:
```
venv\Scripts\activate
```
- Linux/Mac:
```
source venv/bin/activate
```
### 4. Install dependencies
```
This project does not require any external dependencies.  
All required modules are part of Python’s standard library.
```
### 5. Run the program
```
python -m src.central_logging.main
```
### 6. Check outputs

- Logs: logs/application.log



