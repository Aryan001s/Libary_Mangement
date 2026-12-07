# Book Library
 
## Overview
 
Book Library is a command-line application written in Python that provides information about a small catalogue of books. The user enters a book identification number, and the program displays the corresponding title, author, genre, price, and publication date.
 
## Features
 
- Menu-driven interface operated through the terminal
- Retrieval of book details by unique ID
- Graceful handling of unrecognised book IDs
- Option to continue or exit after each lookup
 
## Catalogue
 
| ID  | Title                     | Author                          | Genre                   | Price | Launch Date      |
|-----|---------------------------|---------------------------------|-------------------------|-------|------------------|
| 101 | Python Crash Course       | Eric Matthes                    | Programming             | ₹599  | 01 January 2015  |
| 102 | Data Science from Scratch | Joel Grus                       | Data Science            | ₹699  | 01 April 2015    |
| 103 | A Modern Approach         | Stuart Russell and Peter Norvig | Artificial Intelligence | ₹899  | 01 December 1994 |
| 104 | Atomic Habits             | James Clear                     | Self-Help               | ₹399  | 16 October 2018  |
 
## Requirements
 
- Python 3.x
- No external libraries are required
 
## Installation and Usage
 
1. Clone the repository:
 
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```
 
2. Run the program:
 
```bash
python Book_libabary.py
```
 
3. Enter a valid book ID (101–104) when prompted. After the details are displayed, enter `201` to view the menu option or `202` to exit.
 
## Sample Output
 
```text
 Main Menu Enter the id to get the infromation of book
 
101 : Python Crash Course
102 : Data Science from Scratch
103 : A Modern Approach
104 : Atomic Habits
Enter the book id 104
The Book name is Atomic Habits
Author: James Clear
Genre: Self-Help
Price: 399
Launch Date:16 October 2018
201 : For Menu
202 : For End
Enter the id which you want to prodece 202
Thank you 🙏
```
 
## Project Structure
 
| Function      | Description                                                  |
|---------------|--------------------------------------------------------------|
| `for_menu()`  | Displays the main menu listing all book IDs and titles       |
| `start_end()` | Accepts a book ID and displays the corresponding book details |
| `exit_fun()`  | Displays a closing message upon termination of the program   |
 
## Planned Enhancements
 
- Store book records in a dictionary or JSON file in place of conditional statements
- Introduce input validation to handle non-numeric entries
- Allow repeated searches within a loop until the user chooses to exit
- Ensure option `201` returns the user to the main menu
- Apply a consistent currency format (₹) across all price entries
- Support adding, editing, and deleting book records
 
## Contributing
 
Contributions are welcome. To contribute, please fork the repository, create a feature branch, commit your changes, and submit a pull request for review.
 
## License
 
This project is released under the [MIT License](LICENSE).
 
