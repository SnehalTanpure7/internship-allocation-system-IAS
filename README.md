# Internship Allocation System (IAS)

A web-based Internship Allocation System that connects students, companies, and departments through a centralized platform.

## About the Project

The Internship Allocation System (IAS) is designed to simplify and manage the internship process for students, companies, and college departments.

Companies can register and submit internship details. Departments can review and approve or reject company registrations. Students can explore available internships, register for opportunities, and track their internship status.

The system provides a centralized platform for internship information, registration, approval, and tracking.

## Key Features

- **Company Module:** Company registration, profile management, and internship domain submission.
- **Department Module:** Company verification, approval/rejection, and student registration monitoring.
- **Student Module:** Student registration, internship exploration, and application tracking.
- **Centralized Management:** Connects students, companies, and departments.
- **Syllabus Management:** Supports sharing internship-related syllabus documents.
- **Chatbot:** Provides chatbot functionality within the system.

## Technologies Used

**Frontend:**
- HTML
- CSS
- JavaScript
- Bootstrap

**Backend:**
- Python
- Flask
- Jinja2

**Database:**
- SQLite

**Tools:**
- Visual Studio Code
- Git
- GitHub

## Project Modules

1. Company
2. Department
3. Student
4. Shared Folder

## Project Structure

```text
Internship-Allocation-System-IAS/
│
├── company/
├── department/
├── student/
├── shared_folder/
│   └── syllabus/
│
├── app.py
├── main.py
├── database.py
├── chatbot_shared.py
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SnehalTanpure7/internship-allocation-system-IAS.git
```

### 2. Open the Project Folder

```bash
cd internship-allocation-system-IAS
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Database Setup

The project uses SQLite for database management. The database setup and table initialization are handled through the project's `database.py` module.

**Note:** The database file is not included in this repository. It needs to be initialized on the local system.

### 7. Run the Project

Run the application's main entry-point file after completing the database setup.

```bash
python main.py
```

Open the local URL displayed in the terminal in your browser.

## Future Scope

- Improve internship application tracking.
- Add more reporting and analytics features.
- Enhance chatbot functionality.
- Improve user experience and security.

## Author

**Snehal Tanpure**

Diploma in Computer Technology Student

GitHub: [SnehalTanpure7](https://github.com/SnehalTanpure7)

---

⭐ If you find this project useful, feel free to explore the repository!
