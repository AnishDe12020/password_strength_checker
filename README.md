# Password Strength Checker

A simple GUI password strength checker built with wxPython and regex.

## Features

- Real-time password strength checking
- Visual feedback with color-coded strength levels
- Requirements checklist:
  - At least 8 characters
  - At least one uppercase letter
  - At least one lowercase letter
  - At least one digit
  - At least one special character
- Show/Hide password toggle
- Progress bar indicating strength level

## Requirements

- Python 3.8+
- wxPython 4.2.1+

## Installation

Using uv:

```bash
uv sync
```

## Usage

Run the application:

```bash
python password_strength_checker.py
```

Or with uv:

```bash
uv run password_strength_checker.py
```

## How it works

The checker uses regex patterns to validate:
- Length: Checks if password has at least 8 characters
- Uppercase: `[A-Z]` pattern
- Lowercase: `[a-z]` pattern
- Digit: `\d` pattern
- Special character: `[!@#$%^&*]` pattern

Strength levels:
- **Weak**: 0-2 requirements met
- **Medium**: 3 requirements met
- **Good**: 4 requirements met
- **Strong**: All 5 requirements met

## Screenshots
![](images/1.png)
![](images/2.png)
![](images/3.png)