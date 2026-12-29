# 💳 Pocket ATM – Python OOP Project

A simple ATM simulation built using Python to perform basic banking operations like creating a PIN, depositing money, withdrawing money, and checking the account balance.

## About the Project

I built this project using Python to practise Object-Oriented Programming and understand how different OOP concepts work in an actual program.

The idea was to create a basic ATM system where users can manage their balance using a PIN. Instead of writing everything separately, I used a class to keep the related data and operations together.

The project also includes a counter to track the number of ATM objects created, along with getter and setter methods to work with private variables.

## Features

Here are the operations currently available in the program:

- **Create PIN** – Set a PIN for the ATM account.
- **Deposit Money** – Add money to the account after PIN verification.
- **Withdraw Money** – Withdraw money if the entered PIN is correct and sufficient balance is available.
- **Check Balance** – View the current account balance after PIN verification.
- **Change PIN** – Update the existing PIN using a setter method.
- **Object Counter** – Keep track of the number of ATM objects created.
- **Input Validation** – Prevent deposits or withdrawals with invalid amounts.

## Technologies Used

- Python 3
- Classes and Objects
- Encapsulation
- Static Methods
- Constructors
- Getter and Setter Methods
- Private Variables

## Project Structure

```text
Pocket-ATM/
│
├── pocket_atm.py
└── README.md
```

## OOP Concepts Used

One of the main things I wanted to practise through this project was implementing OOP concepts using Python.

### 1. Classes and Objects

I created a class named `PocketAtm` that contains the ATM-related data and operations.

Objects are created using this class:

```python
obj = PocketAtm()
obj1 = PocketAtm()
```

### 2. Encapsulation

I used private variables to keep the PIN and balance inside the class.

```python
self.__pin = ""
self.__balance = 0
```

These variables are accessed and modified through class methods.

### 3. Constructor

The `__init__()` method initializes the PIN and balance whenever a new object is created.

It also assigns a serial number to each object.

### 4. Static Methods

I used static methods to access and update the class counter.

```python
@staticmethod
def get_counter():
    return PocketAtm.__counter
```

The counter is shared by all objects of the class.

### 5. Getter and Setter Methods

Getter and setter methods are used to access and update the PIN.

```python
def get_pin(self):
    return self.__pin

def set_pin(self, new_pin):
    if type(new_pin) == str:
        self.__pin = new_pin
        print("PIN Changed Successfully")
```

## How to Run

Make sure Python 3 is installed on your system.

**Step 1: Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd Pocket-ATM
```

**Step 3: Run the Python file**

```bash
python pocket_atm.py
```

No external libraries are required.

## Sample Output

```text
$$******* WELCOME TO POCKET ATM *******$$

1. ENTER 1 TO CREATE PIN
2. ENTER 2 TO DEPOSIT
3. ENTER 3 TO WITHDRAW
4. ENTER 4 TO CHECK BALANCE
5. ENTER 5 TO EXIT
```

### Example: Creating a PIN

```text
ENTER YOUR PIN: 1234
PIN SET SUCCESSFULLY
```

### Example: Depositing Money

```text
Enter PIN: 1234
Enter Deposit Amount: 5000
Deposit Successful
```

### Example: Checking Balance

```text
Enter PIN: 1234
Available Amount: 5000
```

*Note: These are sample outputs. Actual results depend on the inputs provided while running the program.*

## What I Learned

While building this project, I got more practice with:

- Creating classes and objects in Python.
- Using private variables for encapsulation.
- Understanding the difference between instance and class variables.
- Working with static methods.
- Using constructors to initialize objects.
- Implementing getter and setter methods.
- Connecting different methods to build a menu-driven application.

## What's Next?

There are a few improvements I would like to make in the future:

- Add better input validation.
- Allow multiple users to have separate accounts.
- Add transaction history.
- Store account details using file handling.
- Improve PIN security.

## About Me

**Revanth Nerella**

B.Tech – Computer Science and Engineering

I enjoy learning programming by building projects and applying the concepts I learn.

Thanks for checking out my project!
