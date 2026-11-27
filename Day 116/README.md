# Day 116 - Medicine Expiry Tracker

A simple interactive medicine expiry tracking application built using Python and Streamlit. It helps users maintain medicine records, monitor expiry dates and identify medicines that have expired or are approaching their expiry dates.

## Features

- Add medicines with their names and expiry dates.
- Display all registered medicine records.
- Identify expired medicines.
- Highlight medicines expiring within the next 30 days.
- Display medicine expiry status.
- Delete individual medicine records.
- View total medicines, expired records and upcoming expiry records.
- Clear all records when required.

## Technologies Used

- Python
- Streamlit
- Datetime Module

## Concepts Practiced

- Python Lists and Dictionaries
- Date and Time Handling
- Conditional Statements
- List Comprehensions
- `timedelta()`
- Streamlit Session State
- Forms and Buttons
- CRUD Operations

## How It Works

1. Enter a medicine name.
2. Select its expiry date.
3. Add the medicine to the tracker.
4. The application calculates its expiry status.
5. Review expired and upcoming expiry records.
6. Delete individual records when no longer needed.

## Expiry Status

- **Expired:** Expiry date has already passed.
- **Expiring Soon:** Expiry date is within the next 30 days.
- **Not Expiring Soon:** Expiry date is more than 30 days away.

## Learning Outcome

Built a practical tracking application while learning date handling, conditional logic, list comprehensions and Streamlit session state.

**Note:** This application is an educational record-keeping tool. It does not determine whether a medicine is safe to use.
