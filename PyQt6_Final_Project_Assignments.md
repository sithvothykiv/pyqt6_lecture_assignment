# PyQt6 Final Project Guidelines & 5 Team Assignments

> **Course Level:** Introductory Python & Basic PyQt6  
> **Team Size:** **2 Students per Team**  
> **Final Deliverables:**  
> 1. Python Source Code (`main.py` + `assets/`)  
> 2. Working **Windows Installer (`Setup.exe`)** built with PyInstaller + Inno Setup  
> 3. Short Live Demo (5–10 minutes, both team members presenting)

---

## 1. Required Python & PyQt6 Concepts (Checklist for All Teams)

Every team **must** demonstrate the concepts learned in class so far (no advanced databases or external web APIs needed—keep all data in memory using Python data structures):

- **Variables & Data Types:** `int`, `float`, `str`, `bool`
- **Strings:** Formatting (`f"..."`), cleaning/searching (`.strip()`, `.lower()`, `.isdigit()`, etc.)
- **Tuples (`tuple`):** Used for fixed/unchanging data (e.g., fixed categories, menu options, grade scales)
- **Dictionaries (`dict`):** Used as the main in-memory storage (e.g., storing items, students, orders, or books by key)
- **Conditions (`if / elif / else`):** Input validation, business rules, warnings, pass/fail or discount checks
- **Loops (`for` / `while`):** Calculating totals/averages, searching/filtering dictionaries, building summary text
- **Functions (`def`):** Clean, reusable functions separating calculations/logic from button clicks
- **PyQt6 GUI + Windows Packaging:** Functional GUI window with custom `.ico` icon, packaged into an installable Windows `Setup.exe`

---

## 2. The 5 Final Project Topics (Choose 1 per 2-Student Team)

---

### Topic 1: Campus Cafe POS & Receipt Generator

**Project Idea:**  
Build a simple Point-of-Sale (POS) desktop app for a small school coffee shop where the cashier selects drinks/snacks, enters quantity, applies a discount code, and generates a formatted text receipt.

- **How Python Concepts Are Used:**
  - **`tuple`:** Store fixed drink categories `("Coffee", "Tea", "Bakery")` and fixed menu items `(("Iced Latte", 2.50), ("Green Tea", 2.00), ...)`.
  - **`dict`:** Store the current customer's shopping cart, e.g., `{"Iced Latte": {"price": 2.50, "qty": 2}}` and valid coupon codes `{"STUDENT10": 0.10}`.
  - **`conditions`:** Validate that quantity > 0, check if a coupon code is valid, or give an automatic discount if subtotal >= \$15.
  - **`loops` & `strings`:** Loop through the cart dictionary to calculate the subtotal, discount, and final total, and format a clean multi-line receipt inside a `QTextEdit`.
  - **`functions`:** `add_item_to_cart()`, `calculate_bill()`, `format_receipt_text()`, `clear_order()`.
- **Suggested PyQt6 Widgets:** `QComboBox` (select item), `QLineEdit` (quantity & coupon code), `QPushButton` (Add, Remove, Checkout, Clear), `QTextEdit` (live cart & receipt preview), `QMessageBox`.
- **2-Member Work Split:**
  - **Member A (GUI & Cart Controls):** Design PyQt6 layout, populate `QComboBox` from tuples, handle Add/Clear buttons, and validate user inputs.
  - **Member B (Billing Logic & Installer):** Write calculation/discount functions, format the receipt string loop, add app icon, and build the Windows `Setup.exe` installer.

---

### Topic 2: Student Score & Gradebook Calculator

**Project Idea:**  
Build a desktop tool for a teacher to enter student IDs, names, and scores for 3 fixed subjects, automatically compute each student's average and letter grade (`A` to `F`), and display class statistics.

- **How Python Concepts Are Used:**
  - **`tuple`:** Store the fixed subject names `("Python", "Math", "English")` and grade boundaries `(("A", 90), ("B", 80), ("C", 70), ("D", 60), ("F", 0))`.
  - **`dict`:** Store student records by Student ID, e.g., `{"S01": {"name": "Sokha", "scores": (85.0, 90.0, 78.0), "avg": 84.33, "grade": "B"}}`.
  - **`conditions`:** Ensure scores are between `0` and `100`, prevent empty names/IDs, and determine Pass/Fail status.
  - **`loops` & `strings`:** Loop over the dictionary to display all students, search students by name/ID (case-insensitive `.lower()`), and find the class average and highest scorer.
  - **`functions`:** `calculate_average()`, `get_letter_grade()`, `search_student()`, `get_class_summary()`.
- **Suggested PyQt6 Widgets:** `QLineEdit` (ID, Name, 3 Subject Scores, Search Box), `QPushButton` (Save Student, Search, Delete, Show Summary), `QTextEdit` or `QListWidget` (display student list), `QLabel` (class stats), `QMessageBox`.
- **2-Member Work Split:**
  - **Member A (Student Form & Validation):** Build the data-entry UI, input validation (`0–100` score checks), and Save/Delete handlers.
  - **Member B (Grading, Search & Installer):** Write average/grade/statistics functions, implement keyword search loop, and package into `Setup.exe`.

---

### Topic 3: Personal Budget & Daily Expense Tracker

**Project Idea:**  
Build a personal finance app where a user sets a monthly budget limit, logs daily expenses by category, filters spending by category, and receives an alert when spending gets too close to or exceeds their budget.

- **How Python Concepts Are Used:**
  - **`tuple`:** Store fixed expense categories `("Food", "Transport", "Study", "Entertainment", "Other")`.
  - **`dict`:** Store category totals and a dictionary of recorded expense items `{1: {"title": "Lunch", "category": "Food", "amount": 3.50}}`.
  - **`conditions`:** Check valid positive numbers; compare total spent against the budget (`Safe` < 80%, `Warning` 80%–100%, `Over Budget!` > 100%).
  - **`loops` & `strings`:** Loop through expenses to compute total spent, remaining balance, and category breakdown text (e.g., `"Food: $25.00 (40%)"`).
  - **`functions`:** `add_expense()`, `calculate_total()`, `filter_by_category()`, `check_budget_status()`.
- **Suggested PyQt6 Widgets:** `QLineEdit` (Monthly Budget, Expense Title, Amount), `QComboBox` (Category selector & Category filter), `QPushButton` (Set Budget, Add Expense, Reset), `QLabel` (Remaining Budget status banner), `QTextEdit` (expense history list).
- **2-Member Work Split:**
  - **Member A (UI & Budget Status Display):** Create the main window layout, budget limit setter, warning color/message logic, and reset controls.
  - **Member B (Expense Dictionary, Filtering & Installer):** Implement add/filter/summary functions using loops & dicts, add `.ico` icon, and build `Setup.exe`.

---

### Topic 4: Mini Quiz & Exam Practice Application

**Project Idea:**  
Build an interactive multiple-choice quiz app (8–10 questions on Python or general knowledge) where a student enters their name, answers questions one by one, and sees a final score card reviewing right and wrong answers.

- **How Python Concepts Are Used:**
  - **`tuple`:** Store immutable answer choices for each question `("A. list", "B. tuple", "C. dict", "D. int")` and rank labels `("Excellent", "Good", "Needs Practice")`.
  - **`dict`:** Store the question bank `{1: {"question": "...", "options": (...), "answer": "B"}}` and the user's selected answers `{1: "B", 2: "A", ...}`.
  - **`conditions`:** Require student name before starting, check if an option is selected before moving next, compare user answer vs. correct answer, and assign final rank.
  - **`loops` & `strings`:** Loop through all questions and user answers at the end to compute the score and build a detailed answer-review report string.
  - **`functions`:** `load_question()`, `check_answer()`, `calculate_final_score()`, `generate_review_report()`.
- **Suggested PyQt6 Widgets:** `QLineEdit` (Student Name), `QLabel` (Question counter & Question text), `QComboBox` or `QRadioButton` / `QCheckBox` (4 choices), `QPushButton` (Start, Next Question, Restart), `QTextEdit` (Final result summary), `QMessageBox`.
- **2-Member Work Split:**
  - **Member A (Quiz Screen & Navigation):** Build the quiz UI, Next/Restart button flow, and question display updates.
  - **Member B (Question Bank, Scoring & Installer):** Prepare the dictionary/tuple question bank, scoring & review report loop, and create the Windows `Setup.exe` installer.

---

### Topic 5: Mini Library Book Borrow & Lookup System

**Project Idea:**  
Build a front-desk app for a small classroom library where the librarian can search books by title/genre, add new books, mark a book as **Borrowed** (with the student's name) or **Returned**, and view all currently borrowed books.

- **How Python Concepts Are Used:**
  - **`tuple`:** Store fixed book genres `("Programming", "Mathematics", "Science", "General")` and allowed statuses `("Available", "Borrowed")`.
  - **`dict`:** Store the book catalog by Book Code, e.g., `{"B101": {"title": "Learn Python", "genre": "Programming", "status": "Available", "borrower": ""}}`.
  - **`conditions`:** Prevent borrowing a book that is already `"Borrowed"`, prevent duplicate Book Codes when adding a book, and require borrower name when checking out.
  - **`loops` & `strings`:** Loop through the catalog dictionary to filter by status (`Available` vs `Borrowed`) or search matching titles using `.strip().lower()`.
  - **`functions`:** `add_new_book()`, `borrow_book()`, `return_book()`, `search_books()`.
- **Suggested PyQt6 Widgets:** `QLineEdit` (Book Code, Title, Borrower Name, Search keyword), `QComboBox` (Genre & Filter by Status), `QPushButton` (Add Book, Borrow, Return, Search), `QTextEdit` or `QListWidget` (Catalog display), `QMessageBox`.
- **2-Member Work Split:**
  - **Member A (Catalog UI & Add/Search Features):** Build the GUI layout, Add Book validation, and keyword/status search UI.
  - **Member B (Borrow/Return Logic & Installer):** Write borrow/return dictionary update functions, preload 5–8 starter books, add app icon, and package `Setup.exe`.

---

## 3. Suggested Grading Rubric (100 Points Total)

| Category | Points | What the Instructor Checks |
| :--- | :---: | :--- |
| **1. Core Python Logic** | **35 pts** | Proper use of `variables`, `strings`, `tuples`, `dictionaries`, `if/else` conditions, `loops`, and clean `functions`. No crashes on empty or invalid inputs. |
| **2. PyQt6 GUI & Usability** | **30 pts** | Clean layout (`QVBoxLayout` / `QHBoxLayout` / `QGridLayout`), clear labels, responsive buttons (Signals & Slots), helpful `QMessageBox` feedback, custom window title & icon. |
| **3. Windows Installer (`Setup.exe`)** | **20 pts** | Installer runs smoothly on a test Windows PC, creates Start Menu/Desktop shortcut, launches without a black console window (`--windowed`), and icons/assets load properly (`resource_path`). |
| **4. Teamwork & Q&A Defense** | **15 pts** | Both Partner A and Partner B explain their code functions and answer basic questions during the demo. |
