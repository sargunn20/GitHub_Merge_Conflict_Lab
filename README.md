# Simple Python Calculator

A beginner-friendly Python calculator application that performs basic arithmetic operations: addition, subtraction, multiplication, and division.

## Project Description

This calculator is a command-line Python program created as part of a university lab assignment focused on Git version control, branching strategies, and merge conflict resolution.

## Features

- Addition
- Subtraction
- Multiplication
- Division (with division-by-zero protection)

## How to Run

```bash
python main.py
```

Follow the on-screen prompts to enter an operation and two numbers. Type `quit` to exit.

## Git Workflow

This project demonstrates the following Git concepts:

1. **Repository Initialization** – `git init` was used to create a local repository.
2. **Branching** – Two feature branches (`feature-addition` and `feature-improvement`) were created from `main`.
3. **Independent Commits** – Changes were made to the same function in both branches, creating the conditions for a merge conflict.
4. **Merge Conflict** – Merging `feature-improvement` into `main` (after `feature-addition` was already merged) produced a genuine Git merge conflict.
5. **Conflict Resolution** – The conflict was manually resolved by editing the affected file, staging it, and completing the merge commit.
6. **Remote Push** – All branches and the final merged `main` were pushed to GitHub.

## Repository

GitHub: https://github.com/sargunn20/GitHub_Merge_Conflict_Lab

## Technologies Used

- Python 3
- Git
- GitHub

## Author

sargunn20
