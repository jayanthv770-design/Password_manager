# Simple Python Password Generator & Manager

A lightweight, beginner-friendly command-line application built with Python to generate random passwords and store account credentials locally in a JSON file.

## Features

* **Random Password Generator:** Creates customizable passwords combining uppercase letters, lowercase letters, numbers, and symbols.
* **Local Storage:** Saves and loads your website credentials automatically using a local `passwords.json` file.
* **Account Lookup:** Quickly search for saved usernames and passwords by website or app name.
* **Zero External Dependencies:** Built entirely with Python's standard library (`json`, `os`, `random`, `string`).

## Prerequisites

* **Python 3.6+** installed on your system.

## Installation & Setup

1. **Clone or download** the script to your local machine and save it as `basic_password_manager.py`.
2. Open your terminal or command prompt and navigate to the folder containing the script:
   ```bash
   cd path/to/your/folder
   ```
3. Run the program:
   ```bash
   python basic_password_manager.py
   ```

## Usage

Once the program starts, select an option from the interactive menu by entering a number from `1` to `5`:

```text
--- Simple Password Manager ---
1. Generate a Password
2. Add a New Account
3. View a Saved Account
4. View All Saved Websites
5. Exit
Choose an option (1-5):
```

* **Option 1:** Enter a desired length (e.g., `12`) to generate a standalone random password.
* **Option 2:** Enter a website name, username/email, and choose whether to auto-generate a password or type your own.
* **Option 3:** Type a saved website name to display its stored username and password.
* **Option 4:** Lists all websites currently saved in your file.
* **Option 5:** Exits the program.

## Project Structure

```text
├── basic_password_manager.py   # Main Python script
├── passwords.json              # Auto-generated file storing saved credentials
└── README.md                   # Project documentation
```

## Security Disclaimer

> **Warning:** This project is designed for educational and beginner practice purposes only. Credentials in `passwords.json` are stored in **plain text** without encryption, and passwords are generated using Python's standard `random` module rather than `secrets`. **Do not use this version to store real, sensitive personal passwords.**
