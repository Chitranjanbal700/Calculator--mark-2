# 🧮 Calculator Mark 2 (Python OOP)

A simple Calculator project built using **Object-Oriented Programming (OOP)** in Python. This project demonstrates the use of **classes, objects, constructors, methods, and conditional statements** to perform basic arithmetic operations.

---

## 📌 Features

- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division
- 🟰 Modulus (Remainder)
- ✅ Division by zero handling

---

## 📂 Project Structure

```
calculator-mark2/
│── calculator.py
│── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system

### Run the Program

```bash
python calculator.py
```

---

## 💻 Example Code

```python
cal = Calculator(22, 44)
cal2 = Calculator(33, 5)

cal.add()
cal.div()

cal2.modulus()
```

---

## 📤 Example Output

```
Answer is 66
Answer is 0.5
Answer is 3
```

---

## 🛠️ Methods

| Method | Description |
|---------|-------------|
| `add()` | Adds two numbers |
| `sub()` | Subtracts the second number from the first |
| `mul()` | Multiplies two numbers |
| `div()` | Divides the first number by the second (handles division by zero) |
| `modulus()` | Returns the remainder after division |

---

## 🧠 OOP Concepts Used

- Classes
- Objects
- Constructors (`__init__`)
- Instance Variables
- Methods
- Conditional Statements (`if-else`)

---

## 📚 Learning Objectives

This project helps beginners understand:

- How to create a class in Python
- How to initialize objects using constructors
- How to call methods using objects
- How to perform arithmetic operations using OOP
- Basic error handling with conditional statements

---

## 🔮 Future Improvements

- User input using `input()`
- Scientific calculator functions
- Menu-driven interface
- Exception handling using `try-except`
- GUI using Tkinter
- Unit testing
