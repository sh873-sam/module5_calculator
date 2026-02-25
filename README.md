This project implements a modular command-line calculator built in Python.

It integrates:

Advanced design patterns (Factory, Strategy, Facade, Observer, Memento)

Persistent data management using pandas

Comprehensive unit testing with pytest

100% test coverage enforcement

Continuous Integration via GitHub Actions

The application supports advanced arithmetic operations, undo/redo state management, persistent history storage, and configuration validation

Core Features
REPL Interface

Continuous Read–Eval–Print Loop

Structured command system

Graceful error handling

Arithmetic Operations

Add, Subtract, Multiply, Divide

Power

Root



Design Patterns
Strategy Pattern

Each arithmetic operation is implemented as an interchangeable strategy class.

Factory Pattern

Creates operation instances dynamically based on user input.

Facade Pattern

The Calculator class provides a simplified interface to operations, history, and state management.

Observer Pattern

Observers respond to calculation events (e.g., logging, auto-saving history).

Memento Pattern

Implements undo/redo functionality by preserving and restoring application state.

Data Management (pandas)

Calculation history stored in a pandas DataFrame

Save history to CSV

Load existing history on demand

Structured, persistent data storage

Configuration

Environment variables supported

Managed using python-dotenv

Configuration validation and error handling included


Set Up
git clone https://github.com/your-username/module5_calculator.git
cd module5_calculator

Create viritul environment
python -m venv .venv

Activate Windows:
python -m venv .venv

Install dependencies:
pip install -r requirements.txt

run the application:
python main.py



Commands
Command	Description
help	Show commands
history	View history
clear	Clear history
undo	Undo last action
redo	Redo last action
save	Save history to CSV
load	Load history from CSV
exit	Exit program

Run tests:  pytest -q
run with coverage:  pytest --cov=app --cov-report=term-missing

Coverage Enforcement
100% unit test coverage required
All modules, branches, and edge cases tested
CI fails if coverage drops below 100%

Continuous Integration
GitHub Actions automatically:
Runs tests on every push and pull request
Enforces 100% coverage
Fails builds if requirements are not met
Workflow file:.github/workflows/tests.yml

Project structure:
module5_calculator/
├── app/
├── tests/
├── .github/workflows/tests.yml
├── main.py
├── requirements.txt
├── pytest.ini
└── README.md



