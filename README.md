# Week 9 – Python Fundamentals

## 1. What are Type Hints and Why Does FastAPI Use Them?

Type hints tell us what type of data a variable, parameter, or function is expected to receive or return.

Python does not enforce type hints at runtime by itself. They mainly help developers understand code and tools like mypy check whether we are using the correct types.

FastAPI uses type hints to validate incoming request data, convert data into the correct types, generate API documentation automatically, and return clear error messages when input is invalid.

## 2. Difference Between List and Tuple

A list and a tuple are both used to store multiple items in Python.

- **List:** A list is mutable, which means we can add, remove, or modify its items.
- **Tuple:** A tuple is immutable, which means we cannot change its items after creation.

Example:

```python
# List
students = ["Om", "Rahul", "Amit"]
students.append("Jay")

# Tuple
coordinates = (21.1702, 72.8311)
```

I would choose a tuple when the data should remain fixed and should not be changed accidentally, such as coordinates or fixed configuration values. I would use a list when I need to add, remove, or update items.

## 3. Project Setup and Commands

### Step 1: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 2: Activate Virtual Environment (Windows)

```powershell
.venv\Scripts\activate
```

### Step 3: Install Requirements

```bash
pip install -r requirements.txt
```

### Step 4: Run Python Files

```bash
python main.py
python second.py
python third.py
```

### Step 5: Run Mypy

Check all Python files with strict type checking:

```bash
mypy --strict main.py second.py third.py
```

### Deactivate Virtual Environment

```bash
deactivate
```