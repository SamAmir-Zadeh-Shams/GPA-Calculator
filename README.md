# GPA Calculator (Python Tkinter)

## Overview

This is a desktop GPA Calculator built using Python and Tkinter. The application allows users to dynamically input course grades and weights, calculate GPA in real time, and save/load grade data for future sessions.

## Features

* Dynamic addition of grade and weight input rows
* Letter grade to GPA conversion (4.0 scale system)
* Weighted GPA calculation
* Enable/disable selection of grade entries
* Save GPA data to local files
* Load previously saved GPA configurations
* Persistent file storage system
* Interactive GUI built with Tkinter

## Grade Scale Used

* A = 4.00
* A- = 3.67
* B+ = 3.33
* B = 3.00
* B- = 2.67
* C+ = 2.33
* C = 2.00
* C- = 1.67
* D+ = 1.33
* D = 1.00
* D- = 0.67
* F = 0.00

## Technologies Used

* Python
* Tkinter (GUI)
* File I/O (saving and loading data)
* Pathlib (file management)
* datetime (logging saves)

## How to Run

1. Ensure Python 3.x is installed
2. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/gpa-calculator.git
   ```
3. Navigate to the project folder:

   ```bash
   cd gpa-calculator
   ```
4. Run the program:

   ```bash
   python main.py
   ```

## How to Use

* Click “+” to add a new grade entry
* Select a letter grade from the dropdown
* Enter the weight for each course
* Click “Calculate” to compute GPA
* Use “Save” to store your data
* Use “Open Saves” to load previous sessions

## Future Improvements

* Add GPA scaling options (4.0 / 4.3 / 5.0 systems)
* Improve UI layout and responsiveness
* Add delete/edit row functionality
* Add data visualization (GPA trend over time)

## Author

Sam Amir-Zadeh-Shams
