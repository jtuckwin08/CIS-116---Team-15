Password Manager – Python Application Capstone

# Menu

| Key | What it does |
|---|---|
| **G** | Generate a password. You enter the site name, username, length (8–50), and whether to include symbols and numbers. The password is shown and saved. |
| **L** | List passwords. Enter a site name (or part of one) to search, or `A` to show everything. |
| **D** | Delete a password. Pick its number from the list. |
| **Q** | Quit. |

Menu letters can be upper or lower case.

# Data file structure

Passwords are saved in `passwords.txt`, which is created automatically in the folder the
program is run from (a relative path). Each saved password is one line with three parts
separated by the `|` character:

```
site|username|password
example.com|sam|ZGc3B&B#I99U
```

When the program starts, it reads each line, splits it on `|`, and turns it into a
dictionary. If the file does not exist, the program starts with an empty list. Lines
that do not have exactly three parts are skipped. Every time a password is added or
deleted, the whole file is written again so it always matches the list.

> Passwords are saved as plain text for this class project. A real password manager
> would encrypt them.

## How the program works

| Concept | Where it is used |
|---|---|
| Decisions | `if / elif / else` in the main menu and in the input checks |
| `while` loops | The main menu loop; the loops that keep asking until the input is valid |
| `for` loops | Reading the file line by line, building the password, searching, and listing |
| Functions | `load_passwords`, `save_passwords`, `pass_details`, `pass_generator`, `pass_list`, `delete_password`. Several take parameters (the list of passwords) and return values (`pass_details` returns a dictionary, `load_passwords` returns a list). |
| Lists | `passwords` holds every saved password |
| Dictionaries | Each password is a dictionary with the keys `site`, `username` and `final` (the generated password) |
| List operations | `append` to add, `pop` to delete, `len` to count, looping to search |
| File handling | `load_passwords` reads `passwords.txt`; `save_passwords` writes it |
| Validation and error handling | `try/except ValueError` for the length and delete number; loops that repeat until the length is 8–50 and the answers are `y` or `n`; `try/except FileNotFoundError` when the file is missing; checks for empty lists before listing or deleting |

# Known limitations

These were found during testing (see `TEST_LOG.md`):

- A `|` character in the site name or username breaks the file format, and that entry is
  skipped the next time the program starts.
- Lines that cannot be read are skipped without a warning, and they are removed the next
  time the file is saved.
- The site name and username can be left empty.
- Because each character is picked at random, a password may not contain a symbol or
  number even when the user asked for one.

# Team contributions

| Member | GitHub username | Contribution |
|---|---|---|
| Devin Lin | @dl8212 | README.md and TESTLOG, functions on the code |
| _Jackson Tuckwin_ | _@jtuckwin08_ | _Comments, logic, and functions in code_ |
| Adam Talla |@adamtallaksu | _e.g. list/search, delete, testing and README_ |

# Testing

All tests are recorded in `TEST_LOG.md`.
