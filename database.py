# 1. Import sqlite3 - This is Python's built-in database library
import sqlite3

# 2. Import Path - Helps us find the correct folder path
from pathlib import Path

# 3. Get the current folder location (F:\IAS\)
BASE_DIR = Path(__file__).resolve().parent

# 4. Set the database file name and location (F:\IAS\ias.db)
DATABASE = BASE_DIR / "database.db"

# 5. Function to connect to the database
def get_db():
    """Connect to the database safely"""
    conn = sqlite3.connect(
        DATABASE,
        timeout=30,
        check_same_thread=False
    )

    conn.row_factory = sqlite3.Row

    # Wait up to 30 seconds if database is locked
    conn.execute("PRAGMA busy_timeout = 30000")

    return conn

# 6. Function to create the domains table
def init_db():
    """Create domains table if it doesn't exist"""
    conn = get_db()
    cursor = conn.cursor()
    
    # SQL command to create table with id and domainName columns
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS domains (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            domainName TEXT NOT NULL
        )
    ''')       
    
# Create department table (admin)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS department (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emailAddress TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            collegeName TEXT NOT NULL,
            departmentName TEXT NOT NULL,
            image TEXT
        )
    ''')
    
    # Insert default department record if not exists
    cursor.execute("SELECT * FROM department WHERE emailAddress = ?", ("dep@ias.com",))
    department_exists = cursor.fetchone()
    
    if not department_exists:
        cursor.execute('''
            INSERT INTO department (emailAddress, password, collegeName, departmentName, image)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            "dep@gmail.com",
            "dep@123",
            "Name of College",
            "Name of Department",
            ""
        ))

    cursor.execute('''
                CREATE TABLE IF NOT EXISTS student (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    studentNumber TEXT NOT NULL,
                    studentName TEXT NOT NULL,
                    mobileNumber TEXT NOT NULL,
                    studentPassword TEXT NOT NULL,
                    image TEXT,
                    registerid INTEGER,
                    registeredOn TEXT
                )
            ''')
    
        # Create department table (admin)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS company (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emailAddress TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            companyName TEXT NOT NULL,
            ownerName TEXT NOT NULL,
            companyWebsite TEXT NOT NULL,
            contactNumber TEXT NOT NULL,
            companyAddress TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Registered',
            reason TEXT,
            image TEXT
        )
    ''')

    cursor.execute('''
            CREATE TABLE IF NOT EXISTS domain_by_company (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                companyid INTEGER NOT NULL,
                domainid INTEGER NOT NULL,
                fees TEXT NOT NULL,
                syllabus TEXT,
                status TEXT DEFAULT 'Requested',
                reason TEXT NULL                
            )
        ''')

    print("✅ Database and table created successfully!")
    conn.commit()
    conn.close()
# 7. Run this code when we execute the file directly
if __name__ == "__main__":
    init_db()