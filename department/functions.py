import sys
from pathlib import Path
from flask import session
# Add parent folder (IAS) to path so we can import database
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database import get_db

def check_department_login(email, password):
    """Validate department login credentials"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM department WHERE emailAddress = ? AND password = ?", (email, password))
    department = cursor.fetchone()

    conn.close()
    return department

def domainAdd(domain_name):
    """Insert a new domain into the database"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if domain already exists
    cursor.execute("SELECT * FROM domains WHERE LOWER(domainName) = LOWER(?)", (domain_name,))
    existing_domain = cursor.fetchone()
    
    if existing_domain:
        conn.close()
        return None  # Domain already exists

    cursor.execute(
        "INSERT INTO domains (domainName) VALUES (?)",
        (domain_name,)
    )
    
    conn.commit()
    domain_id = cursor.lastrowid
    conn.close()
    
    return domain_id

def domainList():
    """Get all domains from database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM domains ORDER BY domainName ASC")
    domains = cursor.fetchall()
    
    conn.close()
    return domains

def get_domain_by_id(domain_id):
    """Get a single domain by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM domains WHERE id = ?", (domain_id,))
    domain = cursor.fetchone()
    
    conn.close()
    return domain

def domainUpdate(domain_id, domain_name):
    """Update a domain name"""
    conn = get_db()
    cursor = conn.cursor()

    # Check if domain already exists
    cursor.execute("SELECT * FROM domains WHERE LOWER(domainName) = LOWER(?) AND id != ?", (domain_name, domain_id))
    existing_domain = cursor.fetchone()
    
    if existing_domain:
        conn.close()
        return None  # Domain already exists
    
    cursor.execute(
        "UPDATE domains SET domainName = ? WHERE id = ?",
        (domain_name, domain_id)
    )
    
    conn.commit()
    conn.close()

def domainDelete(domain_id):
    """Delete a domain by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM domains WHERE id = ?",
        (domain_id,)
    )
    
    conn.commit()
    conn.close()

def domainCount():
    """Get total number of domains"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM domains")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def studentCount():
    """Get total number of students"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM student")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def registeredCompanyCount():
    """Get total number of registered companies"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM company WHERE status='Registered'")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def rejectedCompanyCount():
    """Get total number of rejected companies"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM company WHERE status='Rejected'")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def approvedCompanyCount():
    """Get total number of approved companies"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM company WHERE status='Approved'")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def requestedDomainCount():
    """Get total number of requested domains"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM domain_by_company WHERE status='Requested'")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def rejectedDomainCount():
    """Get total number of rejected domains"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM domain_by_company WHERE status='Rejected'")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def approvedDomainCount():
    """Get total number of approved domains"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM domain_by_company WHERE status='Approved'")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def registeredStudentCount():
    """Get total number of registered students"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM student WHERE registerid is NOT NULL")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def waitingStudentCount():
    """Get total number of waiting students"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) AS total FROM student WHERE registerid is NULL")
    result = cursor.fetchone()
    
    conn.close()
    return result['total'] if result else 0

def studentAdd(studentNumber, studentName, studentMobile, studentPassword):
    """Insert a new student into the database"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if student already exists
    cursor.execute("SELECT * FROM student WHERE LOWER(mobileNumber) = LOWER(?)", (studentMobile,))
    existing_student = cursor.fetchone()
    
    if existing_student:
        conn.close()
        return None  # Student already exists

    cursor.execute(
        "INSERT INTO student (studentNumber, studentName, mobileNumber, studentPassword) VALUES (?, ?, ?, ?)",
        (studentNumber, studentName, studentMobile, studentPassword)
    )
    
    conn.commit()
    student_id = cursor.lastrowid
    conn.close()
    
    return student_id

def studentList():
    """Get all students from database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM student ORDER BY id DESC")
    students = cursor.fetchall()
    
    conn.close()
    return students

def studentUpdate(student_id, studentNumber, studentName, studentMobile, studentPassword):
    """Update a student's information"""
    conn = get_db()
    cursor = conn.cursor()

    # Check if student already exists
    cursor.execute("SELECT * FROM student WHERE LOWER(mobileNumber) = LOWER(?) AND id != ?", (studentMobile, student_id))
    existing_student = cursor.fetchone()
    
    if existing_student:
        conn.close()
        return None  # Student already exists
    
    cursor.execute(
        "UPDATE student SET studentNumber = ?, studentName = ?, mobileNumber = ?, studentPassword = ? WHERE id = ?",
        (studentNumber, studentName, studentMobile, studentPassword, student_id)
    )
    
    conn.commit()
    conn.close()
    return True  # Successfully updated student

def studentDelete(student_id):
    """Delete a student by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM student WHERE id = ?",
        (student_id,)
    )
    
    conn.commit()
    conn.close()

def get_student_by_id(student_id):
    """Get a single student by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM student WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    
    conn.close()
    return student

def registeredCompanyList():
    """Get all domains from database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM company where status='Registered' ORDER BY id DESC")
    domains = cursor.fetchall()
    
    conn.close()
    return domains

def companyApprove(company_id):
    """Approve a company by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE company SET status = 'Approved' WHERE id = ?",
        (company_id,)
    )
    
    conn.commit()
    conn.close()

def domainApprove(domain_id):
    """Approve a domain by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE domain_by_company SET status = 'Approved' WHERE id = ?",
        (domain_id,)
    )
    
    conn.commit()
    conn.close()

def approvedCompanyList():
    """Get all approved companies from database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM company where status='Approved' ORDER BY id DESC")
    domains = cursor.fetchall()
    
    conn.close()
    return domains

def rejectedCompanyList():
    """Get all rejected companies from database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM company where status='Rejected' ORDER BY id DESC")
    domains = cursor.fetchall()
    
    conn.close()
    return domains

def companyReject(company_id, reason):
    """Reject a company by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE company SET status = 'Rejected', reason = ? WHERE id = ?",
        (reason, company_id)
    )
    
    conn.commit()
    conn.close()

def domainReject(domain_id, reason):
    """Reject a domain by ID"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE domain_by_company SET status = 'Rejected', reason = ? WHERE id = ?",
        (reason, domain_id)
    )
    
    conn.commit()
    conn.close()

def requestedDomainList():
    """Get all requested domains from database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT dbc.*, d.domainName, c.companyName FROM domain_by_company dbc, domains d, company c WHERE dbc.status = 'Requested' and c.id = dbc.companyid and dbc.domainid = d.id")
    domains = cursor.fetchall()

    conn.close()
    return domains

def rejectedDomainList():
    """Get all rejected domains from database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT dbc.*, d.domainName, c.companyName FROM domain_by_company dbc, domains d, company c WHERE dbc.status = 'Rejected' and c.id = dbc.companyid and dbc.domainid = d.id")
    domains = cursor.fetchall()

    conn.close()
    return domains

def approvedDomainList():
    """Get all approved domains from database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT dbc.*, d.domainName, c.companyName FROM domain_by_company dbc, domains d, company c WHERE dbc.status = 'Approved' and c.id = dbc.companyid and dbc.domainid = d.id")
    domains = cursor.fetchall()

    conn.close()
    return domains

def passwordChange(department_id, old_password, new_password, confirm_password):
    """Change the password for the logged-in department"""
    conn = get_db()
    cursor = conn.cursor()

    # Check if the old password is correct
    cursor.execute("SELECT * FROM department WHERE id = ? AND password = ?", (department_id, old_password))
    existing_department = cursor.fetchone()

    if not existing_department:
        conn.close()
        return 'wrong_old_password'  # Old password is incorrect

    if new_password != confirm_password:
        conn.close()
        return 'password_mismatch'  # New password and confirm password do not match
    
    if new_password == confirm_password:
        cursor.execute("update department set password = ? where id = ?", (new_password, department_id))  
    conn.commit()
    conn.close()

    return True  # Successfully changed password

def get_profile_details(department_id):
    """Get profile details for the logged-in department"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM department WHERE id = ?", (department_id,))
    profile_details = cursor.fetchone()

    conn.close()
    return profile_details

def update_profile(department_id, collegeName, departmentName, emailAddress, image_filename):
    """Update profile details for the logged-in department"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE department SET collegeName = ?, departmentName = ?, emailAddress = ?, image = ? WHERE id = ?",
        (collegeName, departmentName, emailAddress, image_filename, department_id)
    )
    
    conn.commit()
    conn.close()
    return True  # Successfully updated profile

def registeredStudentList():
    """Get all registered students from database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT s.*, d.domainName, c.companyName FROM student s, domain_by_company dbc, domains d, company c WHERE s.registerid = dbc.id AND dbc.domainid = d.id AND dbc.companyid = c.id and c.status = 'Approved' and dbc.status = 'Approved' and s.registerid is NOT NULL ORDER BY s.id DESC")
    students = cursor.fetchall()
    
    conn.close()
    return students

def waitingStudentList():
    """Get all waiting students from database"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM student WHERE registerid is NULL ORDER BY id DESC")
    students = cursor.fetchall()
    
    conn.close()
    return students

def domainRegisteredStudentList():
    """Get all registered students for a specific domain from database"""
    conn = get_db()
    cursor = conn.cursor()    
    depid = session.get('department_id')
    cursor.execute("SELECT d.domainName,dbc.id as registerid,(SELECT COUNT(*) FROM student s WHERE s.registerid = dbc.id) as domain_wise_student_count from domain_by_company dbc, domains d, company c, department dp WHERE dbc.domainid = d.id AND dbc.companyid = c.id AND dbc.status = 'Approved' AND dp.id = ?", (depid,))
    students = cursor.fetchall()
    
    conn.close()
    return students
