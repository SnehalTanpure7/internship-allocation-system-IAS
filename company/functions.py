import sys
import sqlite3
from pathlib import Path
from flask import session
# Add parent folder (IAS) to path so we can import database
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database import get_db

def register_company(company_name, owner_name, company_website,
                     contact_number, company_address,
                     email_address, password, reason):

    conn = get_db()

    try:
        cursor = conn.cursor()

        # Check if company already exists
        cursor.execute(
            "SELECT * FROM company WHERE LOWER(companyName) = LOWER(?)",
            (company_name,)
        )

        existing_company = cursor.fetchone()

        if existing_company:
            return None

        # Insert company details
        cursor.execute("""
            INSERT INTO company
            (companyName, ownerName, companyWebsite, contactNumber,
             companyAddress, emailAddress, password, reason)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            company_name,
            owner_name,
            company_website,
            contact_number,
            company_address,
            email_address,
            password,
            reason
        ))

        conn.commit()

        company_id = cursor.lastrowid

        return company_id

    except sqlite3.OperationalError:
        conn.rollback()
        raise

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
def check_company_login(email, password):
    """Validate company login credentials"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM company WHERE emailAddress = ? AND password = ?", (email, password))
    company = cursor.fetchone()

    conn.close()
    return company


def domainList():
    """Fetch all domains from the database"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT dbc.*, d.domainName FROM domain_by_company dbc, domains d, company c WHERE dbc.status = 'Requested' AND dbc.companyid = ? and c.id = dbc.companyid AND dbc.domainId = d.id", (comid,))
    domains = cursor.fetchall()

    conn.close()
    return domains

def rejectedDomainList():
    """Fetch all rejected domains for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT dbc.*, d.domainName FROM domain_by_company dbc, domains d, company c WHERE dbc.status = 'Rejected' AND dbc.companyid = ? and c.id = dbc.companyid AND dbc.domainId = d.id", (comid,))
    rejected_domains = cursor.fetchall()

    conn.close()
    return rejected_domains

def approvedDomainList():
    """Fetch all approved domains for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT dbc.*, d.domainName FROM domain_by_company dbc, domains d, company c WHERE dbc.status = 'Approved' AND dbc.companyid = ? and c.id = dbc.companyid AND dbc.domainId = d.id", (comid,))
    approved_domains = cursor.fetchall()

    conn.close()
    return approved_domains

def get_all_domains():
    """Fetch all domains from the database for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM domains")
    all_domains = cursor.fetchall()

    conn.close()
    return all_domains

def add_domain(domain_id, fees, filename):
    """Add a new domain for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    # Check if the domain already exists for this company
    cursor.execute("SELECT * FROM domain_by_company WHERE domainid = ? AND companyid = ?", (domain_id, session.get('company_id')))
    existing_domain = cursor.fetchone()

    if existing_domain:
        conn.close()
        return None  # Domain already exists for this company

    cursor.execute(
        "INSERT INTO domain_by_company (domainId, companyid, fees, syllabus) VALUES (?, ?, ?, ?)",
        (domain_id, session.get('company_id'), fees, filename)
    )

    conn.commit()
    domain_added_id = cursor.lastrowid
    conn.close()

    return domain_added_id

def get_domain_by_id(domain_id):
    """Fetch a specific domain by its ID"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM domain_by_company WHERE id = ?", (domain_id,))
    domain = cursor.fetchone()

    conn.close()
    return domain

def update_domain(dbcid, domain_name, fees, filename):
    """Update an existing domain for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    # Check if the domain exists for this company
    cursor.execute("SELECT * FROM domain_by_company WHERE id != ? AND companyid = ? and domainid = ?", (dbcid, session.get('company_id'), domain_name))
    existing_domain = cursor.fetchone()
    if existing_domain:
        conn.close()
        return 'Already_Exists'  # Domain already exists for this company
    else:
        cursor.execute(
            "UPDATE domain_by_company SET domainid = ?, fees = ?, syllabus = ? WHERE id = ? AND companyid = ?",
            (domain_name, fees, filename, dbcid, session.get('company_id'))
        )

        conn.commit()
        conn.close()

        return True  # Successfully updated

def domainDelete(domain_id):
    """Delete a domain for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM domain_by_company WHERE id = ? AND companyid = ?", (domain_id, session.get('company_id')))

    conn.commit()
    conn.close()

    return True  # Successfully deleted

def update_reapprove_domain(domain_id, domain_name, fees, filename, domainReapprove):
    """Update a domain for re-approval for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    if domainReapprove == 'Yes':
        cursor.execute(
            "UPDATE domain_by_company SET domainid = ?, fees = ?, syllabus = ?, status = 'Requested' WHERE id = ? AND companyid = ?",
            (domain_name, fees, filename, domain_id, session.get('company_id'))
        )
    else:
        cursor.execute(
            "UPDATE domain_by_company SET domainid = ?, fees = ?, syllabus = ? WHERE id = ? AND companyid = ?",
            (domain_name, fees, filename, domain_id, session.get('company_id'))
        )

    conn.commit()
    conn.close()

    return True  # Successfully updated

def get_profile_details(company_id):
    """Fetch profile details for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM company WHERE id = ?", (company_id,))
    profile_details = cursor.fetchone()

    conn.close()
    return profile_details

def update_profile(company_id, company_name, owner_name, company_website, contact_number, company_address, email_address, filename):
    """Update profile details for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE company SET companyName = ?, ownerName = ?, companyWebsite = ?, contactNumber = ?, companyAddress = ?, emailAddress = ?, image = ? WHERE id = ?",
        (company_name, owner_name, company_website, contact_number, company_address, email_address, filename, company_id)
    )

    conn.commit()
    conn.close()

    return True  # Successfully updated

def passwordChange(company_id, old_password, new_password, confirm_password):
    """Change the password for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    # Check if the old password is correct
    cursor.execute("SELECT * FROM company WHERE id = ? AND password = ?", (company_id, old_password))
    existing_company = cursor.fetchone()

    if not existing_company:
        conn.close()
        return 'wrong_old_password'  # Old password is incorrect

    if new_password != confirm_password:
        conn.close()
        return 'password_mismatch'  # New password and confirm password do not match
    
    if new_password == confirm_password:
        cursor.execute("update company set password = ? where id = ?", (new_password, company_id))  
    conn.commit()
    conn.close()

    return True  # Successfully changed password

def requestedDomainCount():
    """Count the number of requested domains for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT COUNT(*) FROM domain_by_company WHERE status = 'Requested' AND companyid = ?", (comid,))
    total = cursor.fetchone()
    conn.close()
    return total[0] if total else 0

def rejectedDomainCount():
    """Count the number of rejected domains for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT COUNT(*) FROM domain_by_company WHERE status = 'Rejected' AND companyid = ?", (comid,))
    total = cursor.fetchone()
    conn.close()
    return total[0] if total else 0

def approvedDomainCount():
    """Count the number of approved domains for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT COUNT(*) FROM domain_by_company WHERE status = 'Approved' AND companyid = ?", (comid,))
    total = cursor.fetchone()
    conn.close()
    return total[0] if total else 0

def registeredStudentList():
    """Get the list of registered students for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT s.*, d.domainName FROM student s, domain_by_company dbc, domains d, company c WHERE s.registerid = dbc.id AND dbc.companyid = c.id AND dbc.domainid = d.id AND dbc.status = 'Approved' AND c.id = ?", (comid,))
    registeredStudents = cursor.fetchall()
    conn.close()
    return registeredStudents

def registeredStudentCount():
    """Count the number of registered students for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT COUNT(*) FROM student s, domain_by_company dbc, company c WHERE s.registerid = dbc.id AND dbc.companyid = c.id AND dbc.status = 'Approved' AND c.id = ?", (comid,))
    total = cursor.fetchone()
    conn.close()
    return total[0] if total else 0

def update_profile(company_id, company_name, owner_name, company_website, contact_number, company_address, email_address, image_filename):
    """Update profile details for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE company SET companyName = ?, ownerName = ?, companyWebsite = ?, contactNumber = ?, companyAddress = ?, emailAddress = ?, image = ? WHERE id = ?",
        (company_name, owner_name, company_website, contact_number, company_address, email_address, image_filename, company_id)
    )
    
    conn.commit()
    conn.close()
    return True  # Successfully updated profile

def domainRegisteredStudentList():
    """Get the list of registered students for a specific domain for the logged-in company"""
    conn = get_db()
    cursor = conn.cursor()
    comid = session.get('company_id')
    cursor.execute("SELECT d.domainName,dbc.id as registerid,(SELECT COUNT(*) FROM student s WHERE s.registerid = dbc.id) as domain_wise_student_count from domain_by_company dbc, domains d, company c WHERE dbc.domainid = d.id AND dbc.companyid = c.id AND dbc.status = 'Approved' AND c.id = ?", (comid,))
    registeredStudents = cursor.fetchall()
    conn.close()
    return registeredStudents