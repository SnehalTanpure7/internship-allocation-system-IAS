import sys
from pathlib import Path
from flask import session, redirect, url_for

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from database import get_db

def check_student_login(mobileNumber, password):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student WHERE mobileNumber = ? AND studentPassword = ?", (mobileNumber, password))
    student = cursor.fetchone()

    conn.close()
    return student

def approvedCompanyList():
    if not session.get('student_logged_in'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM company WHERE status = 'Approved' order by companyName asc")
    approved_companies = cursor.fetchall()

    conn.close()
    return approved_companies

def approvedDomainList():
    if not session.get('student_logged_in'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM domains order by domainName asc")
    approved_domains = cursor.fetchall()

    conn.close()
    return approved_domains

def approvedCompanyCount():
    if not session.get('student_logged_in'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) as count FROM company WHERE status = 'Approved'")
    result = cursor.fetchone()
    approved_company_count = result['count'] if result else 0

    conn.close()
    return approved_company_count

def all_companies_with_domains(company_id='', domain_id=''):
    if not session.get('student_logged_in'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT dbc.*, c.companyName, d.domainName FROM domain_by_company dbc, domains d, company c where dbc.domainid = d.id and dbc.companyid = c.id and c.status = 'Approved' and dbc.status = 'Approved'"
    params = []

    if company_id:
        query += " and dbc.companyid = ?"
        params.append(company_id)

    if domain_id:
        query += " and dbc.domainid = ?"
        params.append(domain_id)

    query += " order by dbc.id asc"
    cursor.execute(query, params)
    all_company_with_domains = cursor.fetchall()

    conn.close()
    return all_company_with_domains

def registerme(student_id, registerid):
    if not session.get('student_logged_in'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()   

    # Update the student's registerid and registeredOn fields
    cursor.execute("UPDATE student SET registerid = ?, registeredOn = datetime('now') WHERE id = ?", (registerid, student_id))
    conn.commit()
    conn.close()
    return True  # Registration successful

def get_registration_status(student_id):
    if not session.get('student_logged_in'):
        return redirect(url_for('login'))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT s.*, d.domainName, c.companyName, dbc.fees, c.ownerName, c.contactNumber, c.companyWebsite, c.companyAddress, c.emailAddress, dbc.syllabus FROM student s, domain_by_company dbc, company c, domains d WHERE s.registerid = dbc.id AND dbc.companyid = c.id AND dbc.domainid = d.id AND s.id = ?", (student_id,))
                                                                                                                                                                                                              
    result = cursor.fetchone()

    conn.close()
    return result if result else None

def passwordChange(student_id, old_password, new_password, confirm_password):
    """Change the password for the logged-in student"""
    conn = get_db()
    cursor = conn.cursor()

    # Check if the old password is correct
    cursor.execute("SELECT * FROM student WHERE id = ? AND studentPassword = ?", (student_id, old_password))
    existing_student = cursor.fetchone()

    if not existing_student:
        conn.close()
        return 'wrong_old_password'  # Old password is incorrect

    if new_password != confirm_password:
        conn.close()
        return 'password_mismatch'  # New password and confirm password do not match
    
    if new_password == confirm_password:
        cursor.execute("update student set studentPassword = ? where id = ?", (new_password, student_id))  
    conn.commit()
    conn.close()

    return True  # Successfully changed password

def get_profile_details(student_id):
    """Fetch profile details for the logged-in student"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student WHERE id = ?", (student_id,))
    profile_details = cursor.fetchone()

    conn.close()
    return profile_details

def update_profile(student_id, image_filename):
    """Update profile details for the logged-in student"""
    conn = get_db()
    cursor = conn.cursor()

    # Update the student's profile details
    cursor.execute("UPDATE student SET image = ? WHERE id = ?", (image_filename, student_id))
    conn.commit()
    conn.close()
    return True  # Profile update successful