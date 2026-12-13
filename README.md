
# Secure Coding Review Tool

## Project Overview
Secure Coding Review is a Python-based educational tool that checks Python source code for some common security weaknesses.

## Features
- Detects use of eval().
- Detects use of exec().
- Identifies hardcoded passwords.
- Checks for possible unsafe input handling.
- Detects debug mode enabled.
- Checks Python syntax.
- Provides suggestions to improve code security.

## Technologies Used
- Python
- Regular Expressions
- AST Module

## Project Structure
- secure_review.py – Main code review tool.
- sample_code.py – Sample program containing security mistakes.
- README.md – Project documentation.

## How to Run
1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run the command:

   python secure_review.py

4. Enter the Python file name when requested:

   sample_code.py

5. View the security review results.

## Purpose
The purpose of this project is to understand common coding mistakes and learn secure programming practices.

## Disclaimer
This is a basic educational code-review tool. It uses simple pattern checks and is not a complete security scanner.