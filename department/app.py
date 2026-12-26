from flask import Flask, render_template, request, redirect, url_for, flash, session, send_from_directory
import os
from pathlib import Path
app = Flask(__name__)
app.secret_key = 'my-super-secret-key-2026'

# Import our domain functions
from functions import domainAdd, domainList, get_domain_by_id, domainUpdate, domainDelete, check_department_login, domainCount,registeredCompanyList,companyApprove,approvedCompanyList, companyReject, rejectedCompanyList, studentCount, studentAdd, studentList, get_student_by_id, studentUpdate, studentDelete, requestedDomainList, registeredCompanyCount, rejectedCompanyCount, approvedCompanyCount, requestedDomainCount, rejectedDomainCount, approvedDomainCount, registeredStudentCount, waitingStudentCount, domainApprove, domainReject, rejectedDomainList, approvedDomainList, passwordChange, get_profile_details, update_profile, registeredStudentList, waitingStudentList, domainRegisteredStudentList

# Company's own folder (for profile images)
DEPARTMENT_BASE_DIR = Path(__file__).resolve().parent

# IAS root folder (for shared syllabus)
IAS_BASE_DIR = Path(__file__).resolve().parent.parent

# ===== FOLDER CONFIGURATION =====
# Syllabus - Shared folder (common for all modules)
SHARED_SYLLABUS_FOLDER = os.path.join(IAS_BASE_DIR, 'shared_folder', 'syllabus')
os.makedirs(SHARED_SYLLABUS_FOLDER, exist_ok=True)

# Profile images - Company's own folder
PROFILE_UPLOAD_FOLDER = os.path.join(DEPARTMENT_BASE_DIR, 'static', 'profile')
os.makedirs(PROFILE_UPLOAD_FOLDER, exist_ok=True)

# ===== APP CONFIG =====
app.config['SYLLABUS_UPLOAD_FOLDER'] = SHARED_SYLLABUS_FOLDER
app.config['PROFILE_UPLOAD_FOLDER'] = PROFILE_UPLOAD_FOLDER
# ===== IASI CHATBOT =====
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from chatbot_shared import create_chatbot

app.register_blueprint(create_chatbot("department", "department_logged_in", "department staff"))

@app.route("/department/login", methods=["GET", "POST"])
def login():   
    
    if request.method == "POST":
        email = request.form.get("emailAddress", "").strip()
        password = request.form.get("password", "").strip()

        department = check_department_login(email, password)
        # ✅ Check if department exists (not None)
        if department:
            # Login successful
            session['department_logged_in'] = True
            session['department_id'] = department['id']
            session['department_name'] = department['departmentName']
            session['college_name'] = department['collegeName']            
            
            flash("Login successful!", "success")
            return redirect(url_for('index'))
        else:
            flash("Invalid email or password!", "danger")
            return render_template("login.html")
    # For now, just show the login page
    return render_template("login.html")

@app.route("/department/studentDelete/<int:student_id>")
def student_delete(student_id):
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    
    studeid = studentDelete(student_id)
    
    flash("Student deleted successfully!", "success")
    return redirect(url_for('student_list'))

@app.route("/department/index")
def index():   
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))

    # Get domain count
    total_domains = domainCount()
    total_students = studentCount()
    total_registered_companies = registeredCompanyCount()
    total_rejected_companies = rejectedCompanyCount()
    total_approved_companies = approvedCompanyCount()
    total_requested_domains = requestedDomainCount()
    total_rejected_domains = rejectedDomainCount()
    total_approved_domains = approvedDomainCount()
    total_registered_students = registeredStudentCount()
    total_waiting_students = waitingStudentCount()
    domainwiseRegisteredStudents = domainRegisteredStudentList()
    # For now, just show the login page
    return render_template("index.html", total_domains=total_domains, total_students=total_students, total_registered_companies=total_registered_companies, total_rejected_companies=total_rejected_companies, total_approved_companies=total_approved_companies, total_requested_domains=total_requested_domains, total_rejected_domains=total_rejected_domains, total_approved_domains=total_approved_domains, total_registered_students=total_registered_students, total_waiting_students=total_waiting_students, domainwiseRegisteredStudents=domainwiseRegisteredStudents)

@app.route("/department/download-syllabus/<filename>")
def download_syllabus(filename):
    """Download syllabus from shared folder"""
    return send_from_directory(SHARED_SYLLABUS_FOLDER, filename)

@app.route("/department/logout")
def logout():
    # Remove specific session keys
    session.pop('department_logged_in', None)
    session.pop('department_id', None)
    session.pop('department_name', None)
    session.pop('college_name', None)    
    
    flash("Logged out successfully!", "success")
    return redirect(url_for('login'))

# ONLY ONE ROUTE - to display domainList.html
@app.route("/department/domainList")
def domain_list():
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    domains = domainList()
    return render_template("domainList.html", domains=domains)

@app.route("/department/domainAdd", methods=["GET", "POST"])
def domain_add():
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    if request.method == "POST":
        # Get domain name from form
        domain_name = request.form.get("domainName", "").strip()
        # Insert into database using our function
        result = domainAdd(domain_name)

        if result is None:
            # Domain already exists
            flash(f"Domain '{domain_name}' already exists!", "danger")
            return redirect(url_for('domain_add'))
        # Redirect to list page
        flash("Domain added successfully!", "success")
        return redirect(url_for('domain_list'))
    
    return render_template("domainAdd.html")

@app.route("/department/domainUpdate/<int:domain_id>", methods=["GET", "POST"])
def domain_update(domain_id):
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    # Get domain ID from URL (e.g., ?id=1)
    # domain_id = request.args.get('id', type=int)
    
    if not domain_id:
        return "Domain ID is required!", 400
    
    # GET request - Show form with existing data
    if request.method == "GET":
        domain = get_domain_by_id(domain_id)
        
        if not domain:
            return "Domain not found!", 404
        
        return render_template("domainUpdate.html", domain=domain)
    
    # POST request - Update the domain
    if request.method == "POST":
        domain_name = request.form.get("domainName", "").strip()
        
        if not domain_name:
            domain = get_domain_by_id(domain_id)
            return render_template("domainUpdate.html", domain=domain, error="Domain name is required!")
        
        # Update in database        
        result = domainUpdate(domain_id, domain_name)

        if result is None:
            # Domain already exists
            flash(f"Domain '{domain_name}' already exists!", "danger")
            return redirect(url_for('domain_list'))
        
        # Redirect to list page
        flash("Domain updated successfully!", "success")
        return redirect(url_for('domain_list'))
    
@app.route("/department/domainDelete/<int:domain_id>")
def domain_delete(domain_id):
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    """Delete a domain by ID"""
    # Delete from database
    domainDelete(domain_id)
    
    # Redirect to list page
    flash("Domain deleted successfully!", "success")
    return redirect(url_for('domain_list'))

@app.route("/department/registeredCompanyList")
def registered_company_list(): 
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))   
    registeredCompanies = registeredCompanyList()
    return render_template("registeredCompanyList.html", registeredCompanies=registeredCompanies)

@app.route("/department/approvedCompanyList")
def approved_company_list(): 
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))   
    approvedCompanies = approvedCompanyList()
    return render_template("approvedCompanyList.html", approvedCompanies=approvedCompanies)

@app.route("/department/rejectedCompanyList")
def rejected_company_list():
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    rejectedCompanies = rejectedCompanyList()
    return render_template("rejectedCompanyList.html", rejectedCompanies=rejectedCompanies)

@app.route("/department/companyApprove/<int:company_id>")
def approve_company(company_id):
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    
    # Approve the company
    companyApprove(company_id)
    
    flash("Company approved successfully!", "success")
    return redirect(url_for('registered_company_list'))

@app.route("/department/domainApprove/<int:domain_id>")
def approve_domain(domain_id):
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    
    # Approve the company
    domainApprove(domain_id)
    
    flash("Domain approved successfully!", "success")
    return redirect(url_for('approved_domain_list'))

@app.route("/department/companyReject", methods=["POST"])
def reject_company():
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    
    # Get data from form
    company_id = request.form.get("company_id", type=int)
    reason = request.form.get("reason", "").strip()

    companyReject(company_id, reason)
    
    flash("Company rejected successfully!", "success")
    return redirect(url_for('registered_company_list'))

@app.route("/department/domainReject", methods=["POST"])
def reject_domain():
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    
    # Get data from form
    domain_id = request.form.get("domain_id", type=int)
    reason = request.form.get("reason", "").strip()

    domainReject(domain_id, reason)
    
    flash("Domain rejected successfully!", "success")
    return redirect(url_for('requested_domain_list'))

@app.route("/department/requestedDomainList")
def requested_domain_list():
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    requestedDomains = requestedDomainList()
    return render_template("requestedDomainList.html", requestedDomains=requestedDomains)

@app.route("/department/rejectedDomainList")
def rejected_domain_list(): 
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    rejectedDomains = rejectedDomainList()
    return render_template("rejectedDomainList.html", rejectedDomains=rejectedDomains)

@app.route("/department/approvedDomainList")
def approved_domain_list():    
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    approvedDomains = approvedDomainList()
    return render_template("approvedDomainList.html", approvedDomains=approvedDomains)

@app.route("/department/studentList")
def student_list():    
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    students = studentList()
    return render_template("studentList.html", students=students)

@app.route("/department/studentAdd", methods=["GET", "POST"])
def student_add():
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    if request.method == "POST":
        # Handle form submission
        studentNumber = request.form.get("studentNumber").strip()
        studentName = request.form.get("studentName").strip()
        studentMobile = request.form.get("studentMobile").strip()
        studentPassword = request.form.get("studentPassword").strip()

        students = studentAdd(studentNumber, studentName, studentMobile, studentPassword)
        if students is None:
            flash(f"Student with number mobile '{studentMobile}' already exists!", "danger")
            return redirect(url_for('student_add'))
        else:
            flash("Student added successfully!", "success")
            return redirect(url_for('student_list'))
    return render_template("studentAdd.html")

@app.route("/department/studentUpdate/<int:student_id>", methods=["GET", "POST"])
def student_update(student_id):
    # ✅ Check if logged in
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))

    if request.method == 'GET':
        student = get_student_by_id(student_id)
        return render_template("studentUpdate.html", student=student)

    if request.method == 'POST':
        # Handle form submission for updating student
        studentNumber = request.form.get("studentNumber").strip()
        studentName = request.form.get("studentName").strip()
        studentMobile = request.form.get("studentMobile").strip()
        studentPassword = request.form.get("studentPassword").strip()

        studentup = studentUpdate(student_id, studentNumber, studentName, studentMobile, studentPassword)
        if studentup is None:
            flash(f"Student with number mobile '{studentMobile}' already exists!", "danger")
            return redirect(url_for('student_update', student_id=student_id))
        else:
            flash("Student updated successfully!", "success")
            return redirect(url_for('student_list'))

    # For now, just show the update page
    return render_template("studentUpdate.html", student_id=student_id)

@app.route("/department/registeredStudentList")
def registered_student_list():
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    registeredStudents = registeredStudentList()  # Assuming you have a function to get registered students
    return render_template("registeredStudentList.html", registeredStudents=registeredStudents)

@app.route("/department/waitingStudentList")
def waiting_student_list():    
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    waitingStudents = waitingStudentList()  # Assuming you have a function to get waiting students
    return render_template("waitingStudentList.html", waitingStudents=waitingStudents)

@app.route("/department/profile", methods=["GET", "POST"])
def profile():    
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    profile_details = get_profile_details(session.get('department_id'))

    if request.method == "POST":
        # Handle form submission for updating profile
        collegeName = request.form.get("collegeName").strip()
        departmentName = request.form.get("departmentName").strip()
        emailAddress = request.form.get("emailAddress").strip()
        image_file = request.files.get("image")
        existing_image = request.form.get("existing_image")  # Get existing image filename if present
        # Handle image upload
        if image_file and image_file.filename != "":
            # Save the new image            
            if existing_image and existing_image != image_file.filename:
                old_image_path = os.path.join(app.config['PROFILE_UPLOAD_FOLDER'], existing_image)
                if os.path.exists(old_image_path):
                    os.remove(old_image_path)

            image_filename = f"department_{session.get('department_id')}_{image_file.filename}"
            image_path = os.path.join(app.config['PROFILE_UPLOAD_FOLDER'], image_filename)
            image_file.save(image_path)
        else:
            # If no new image is uploaded, keep the existing image
            image_filename = existing_image if existing_image else None

        # Update other profile details
        profileupdate = update_profile(session.get('department_id'), collegeName, departmentName, emailAddress, image_filename)
        if profileupdate:
            flash("Profile updated successfully!", "success")
            return redirect(url_for('profile'))
        else:
            flash("Failed to update profile.", "danger")
            return redirect(url_for('profile'))
    return render_template("profile.html", profile_details=profile_details)

@app.route("/department/changePassword", methods=["GET", "POST"])
def change_password():
    if not session.get('department_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    if request.method == "POST":
        currentPassword = request.form.get("currentPassword", "").strip()
        newPassword = request.form.get("newPassword", "").strip()
        confirmPassword = request.form.get("confirmPassword", "").strip()

        passupdate = passwordChange(session.get('department_id'), currentPassword, newPassword, confirmPassword)
        if passupdate == 'wrong_old_password':
            flash("Current password is incorrect!", "danger")
            return redirect(url_for('change_password'))
        elif passupdate == 'password_mismatch':
            flash("New password and confirm password do not match!", "danger")
            return redirect(url_for('change_password'))
        # Handle password change logic here
        flash("Password changed successfully!", "success")
        return redirect(url_for('change_password'))
    return render_template("changePassword.html")

@app.context_processor
def inject_profile_details():
    """Make profile details available to all templates"""
    if session.get('department_logged_in') and session.get('department_id'):
        try:
            profile_details = get_profile_details(session.get('department_id'))
            return dict(profile_details=profile_details)
        except:
            return dict(profile_details=None)
    return dict(profile_details=None)

if __name__ == "__main__":
    app.run(debug=True, port=5001 ,use_reloader=False)