NAME  :  S MALAR DIVYA
REG NO:  7376251CS279
TITLE :  PERSONAL DIARY MANAGEMENT SYSTEM

## 1. Project Description

The Personal Diary Management System is a Python-based application that allows users to maintain their personal diary entries securely.

The application uses MySQL to store diary entries and user settings permanently. It provides options to add, view, and manage diary entries through a menu-driven interface.

## 2. Technologies Used

- Python
- MySQL 8.0
- MySQL Connector for Python
- VS Code

## 3. Project Files

- `main.py` – Contains the Python program and application logic.
- `database.sql` – Contains SQL commands to create the database and tables.
- `README.txt` – Contains project information and instructions.

## 4. Database Details

Database Name: `personal_diary`

### Table 1: diary_entries

Stores the diary entries.

- id – Unique ID for each entry.
- entry_date – Date of the diary entry.
- title – Title of the entry.
- mood – Mood selected by the user.
- diary_text – Actual diary content.

### Table 2: diary_settings

Stores user settings.

- id – Settings record ID.
- password – Encoded password.
- shift – Caesar cipher shift value.

## 5. Main Features

- Password-based login.
- Limited login attempts.
- Add diary entries with date, title, mood and text.
- Support for multiline diary entries.
- View saved diary entries.
- Search diary entries.
- Organize entries by date.
- Display mood summary.
- Store diary data permanently in MySQL.
- Encode diary content using a Caesar cipher.

## 6. Installation Requirements

Install Python and MySQL on your computer.

Install the MySQL connector using the terminal:

`py -m pip install mysql-connector-python`

## 7. How to Run the Project

Step 1: Open MySQL and execute the commands in `database.sql`.

Step 2: Open `main.py` in VS Code.

Step 3: Update the MySQL connection details in the Python program with your own database username and password.

Step 4: Open the VS Code terminal.

Step 5: Run the program using:

`py main.py`

## 8. How the Project Works

- Python handles user input, menu operations and diary logic.
- MySQL stores diary entries and settings.
- MySQL Connector establishes communication between Python and MySQL.
- The DatabaseManager class handles database operations.
- The DiaryEntry class represents an individual diary entry.
- The Security class handles password and diary text encoding.

## 9. Conclusion

The Personal Diary Management System demonstrates the use of Python programming, object-oriented concepts, exception handling and MySQL database connectivity. It provides a simple way to maintain and retrieve personal diary records.

**Note:** The Caesar cipher provides basic text obfuscation and is not strong encryption. Do not store sensitive personal information using this method.