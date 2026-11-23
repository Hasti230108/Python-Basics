# Day 115 - Token-Based Queue Management System

A simple interactive queue management application built using Python and Streamlit. It simulates a real-world token-based service system where customers receive unique tokens and are served in FIFO (First In, First Out) order.

## Features

- Generate automatic unique token numbers (T001, T002, T003...).
- Register customers using their names.
- Display the currently serving customer.
- Call the next customer in the queue.
- Display all waiting customers with their token numbers.
- Track the total number of waiting customers.
- Count completed services.
- Clear the waiting queue.
- Reset the entire system.

## Technologies Used

- Python
- Streamlit

## Concepts Practiced

- Queue Data Structure (FIFO)
- Python Lists and Dictionaries
- `append()` and `pop(0)`
- Automatic Token Generation
- String Formatting
- Streamlit Session State
- Conditional Statements
- Interactive UI Development

## How It Works

1. Enter a customer's name.
2. Click **Generate Token** to assign a unique token.
3. The customer is added to the waiting queue.
4. Click **Call Next Token** to serve the first customer.
5. The system updates the currently serving customer and completed services count.
6. Continue serving customers in FIFO order.

## Real-World Applications

Queue management systems are useful in:

- Hospitals and clinics
- Banks
- Government service centres
- Customer service counters
- Appointment and registration systems

## Learning Outcome

Learned how the Queue data structure works through a practical token-based application while exploring Streamlit's interactive components and session state management.
