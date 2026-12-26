from flask import Flask, redirect, render_template, request, url_for, flash, session, send_from_directory
import os
from werkzeug.utils import secure_filename
from pathlib import Path
app = Flask(__name__)
app.secret_key = 'my-super-secret-key-2026'

from functions import register_company, check_company_login, domainList, get_all_domains, add_domain, get_domain_by_id,update_domain, get_profile_details, update_profile, passwordChange, requestedDomainCount, rejectedDomainCount, approvedDomainCount, rejectedDomainList, update_reapprove_domain, approvedDomainList, registeredStudentList, registeredStudentCount, domainRegisteredStudentList, domainDelete

# Company's own folder (for profile images)
COMPANY_BASE_DIR = Path(__file__).resolve().parent

# IAS root folder (for shared syllabus)
IAS_BASE_DIR = Path(__file__).resolve().parent.parent

# ===== FOLDER CONFIGURATION =====
# Syllabus - Shared folder (common for all modules)
SHARED_SYLLABUS_FOLDER = os.path.join(IAS_BASE_DIR, 'shared_folder', 'syllabus')
os.makedirs(SHARED_SYLLABUS_FOLDER, exist_ok=True)

# Profile images - Company's own folder
PROFILE_UPLOAD_FOLDER = os.path.join(COMPANY_BASE_DIR, 'static', 'profile')
os.makedirs(PROFILE_UPLOAD_FOLDER, exist_ok=True)

# ===== APP CONFIG =====
app.config['SYLLABUS_UPLOAD_FOLDER'] = SHARED_SYLLABUS_FOLDER
app.config['PROFILE_UPLOAD_FOLDER'] = PROFILE_UPLOAD_FOLDER
# ===== IASI CHATBOT =====
import sys
sys.path.append(str(IAS_BASE_DIR))
from chatbot_shared import create_chatbot

app.register_blueprint(create_chatbot("company", "company_logged_in", "company representatives"))
@app.route("/company/index")
def index():
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    total_requested_domains = requestedDomainCount()  # Get the count of requested domains
    total_rejected_domains = rejectedDomainCount()  # Get the count of rejected domains
    total_approved_domains = approvedDomainCount()  # Get the count of approved domains
    total_registered_students = registeredStudentCount()  # Get the count of registered students
    domainwiseRegisteredStudents = domainRegisteredStudentList()
    return render_template("index.html", total_requested_domains=total_requested_domains, total_rejected_domains=total_rejected_domains, total_approved_domains=total_approved_domains, total_registered_students=total_registered_students, domainwiseRegisteredStudents=domainwiseRegisteredStudents)

@app.route("/company/register", methods=["GET", "POST"])
def register():
    
    if request.method == "POST":
        # Get company details from form
        company_name = request.form.get("companyName", "").strip()
        owner_name = request.form.get("ownerName", "").strip()
        company_website = request.form.get("companyWebsite", "").strip()
        contact_number = request.form.get("contactNumber", "").strip()
        company_address = request.form.get("companyAddress", "").strip()
        email_address = request.form.get("emailAddress", "").strip()
        password = request.form.get("password", "").strip()
        reason = 'no reason'

        # Insert into database using our function
        result = register_company(company_name, owner_name, company_website, contact_number, company_address, email_address, password, reason)

        if result is None:
            # Company already exists
            flash("Company already exists!", "danger")
            return redirect(url_for('register'))
        # Redirect to list page
        flash("Company registered successfully!", "success")
        return redirect(url_for('register'))
    
    return render_template("register.html")


@app.route("/company/login", methods=["GET", "POST"])
def login():   
    
    if request.method == "POST":
        email = request.form.get("emailAddress", "").strip()
        password = request.form.get("password", "").strip()

        company = check_company_login(email, password)
        # ✅ Check if company exists (not None)
        if company:

            status = company['status'].lower()
            if status == 'registered':
                flash("Your account is still under review. Please wait for approval.", "danger")
                return redirect(url_for('login'))

            if status == 'rejected':
                status = company['reason']
                flash(f"Your account has been rejected. Reason: {status}", "danger")
                return redirect(url_for('login'))

            if status == 'approved':
                # Login successful
                session['company_logged_in'] = True
                session['company_id'] = company['id']
                session['company_name'] = company['companyName']
                session['owner_name'] = company['ownerName']            
                
                flash("Login successful!", "success")
                return redirect(url_for('index'))
        else:
            flash("Invalid email or password!", "danger")
            return redirect(url_for('login'))
    # For now, just show the login page
    return render_template("login.html")

@app.route("/company/logout")
def logout():
    # Remove specific session keys
    session.pop('company_logged_in', None)
    session.pop('company_id', None)
    session.pop('company_name', None)
    session.pop('owner_name', None)      
    
    flash("Logged out successfully!", "success")
    return redirect(url_for('login'))

@app.route("/company/domainAdd", methods=["GET", "POST"])
def domain_add():
    # ✅ Check if logged in
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))    

    if request.method == "POST":
        # Handle form submission for adding a domain
        domain_name = request.form.get("domainName", "").strip()
        fees = request.form.get("domainFees", "").strip()
        syllabus_file = request.files.get("domainSyllabus")

        # Create unique filename
        company_id = session.get('company_id')
        filename = f"com_{company_id}_{syllabus_file.filename}"
        filename = secure_filename(filename)
        file_path = os.path.join(app.config['SYLLABUS_UPLOAD_FOLDER'], filename)
        syllabus_file.save(file_path)

        domainadded = add_domain(domain_name, fees, filename)  # Call the function to add the domain
        if domainadded is None:
            flash("Domain already exists!", "danger")
            return redirect(url_for('domain_add'))        
        
        flash("Domain added successfully!", "success")
        return redirect(url_for('domain_list'))
    all_domains = get_all_domains()  # Fetch all domains for the logged-in company
    return render_template("domainAdd.html", all_domains=all_domains)

@app.route("/company/download-syllabus/<filename>")
def download_syllabus(filename):
    """Download syllabus from shared folder"""
    return send_from_directory(SHARED_SYLLABUS_FOLDER, filename)

@app.route("/company/domainList")
def domain_list():
    # ✅ Check if logged in
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    domains = domainList() 
    return render_template("domainList.html", domains=domains)

@app.route("/company/rejectedDomainList")
def rejected_domain_list():
    # ✅ Check if logged in
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    rejected_domains = rejectedDomainList()  # Fetch rejected domains for the logged-in company
    return render_template("rejectedDomainList.html", rejected_domains=rejected_domains)    

@app.route("/company/approvedDomainList")
def approved_domain_list():
    # ✅ Check if logged in
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    approved_domains = approvedDomainList()  # Fetch approved domains for the logged-in company
    return render_template("approvedDomainList.html", approved_domains=approved_domains)

@app.route("/company/domainUpdate/<int:id>", methods=["GET", "POST"])
def domain_update(id):
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))

    if request.method == "GET":
        domain = get_domain_by_id(id)
        all_domains = get_all_domains()
        if domain:
            return render_template("domainUpdate.html", domain=domain, all_domains=all_domains)
        else:
            flash("Domain not found!", "danger")
            return redirect(url_for('domain_list'))

    if request.method == "POST":
        # Handle form submission for updating a domain
        dbcid = request.form.get("dbcid", "").strip()  # Get the domain_by_company id
        domain_name = request.form.get("domainName", "").strip()
        fees = request.form.get("domainFees", "").strip()       
        syllabus_file = request.files.get("domainSyllabus")
        existing_syllabus = request.form.get("existingSyllabus", "").strip()        

        # Check if new file is uploaded
        if syllabus_file and syllabus_file.filename != "":
            # Delete old syllabus file if it exists
            if existing_syllabus:
                old_file_path = os.path.join(app.config['SYLLABUS_UPLOAD_FOLDER'], existing_syllabus)
                if os.path.exists(old_file_path):
                    os.remove(old_file_path)

            # Create unique filename
            company_id = session.get('company_id')
            filename = f"com_{company_id}_{syllabus_file.filename}"
            filename = secure_filename(filename)
            file_path = os.path.join(app.config['SYLLABUS_UPLOAD_FOLDER'], filename)
            syllabus_file.save(file_path)
        else:
            # No new file uploaded, keep the existing syllabus
            filename = existing_syllabus

        # Update the domain in the database
        update_successful = update_domain(dbcid, domain_name, fees, filename)
        if update_successful == 'Already_Exists':
            flash("Domain already exists for this company!", "danger")
        else:
            flash("Domain updated successfully!", "success")

        return redirect(url_for('domain_list'))

@app.route("/company/domainDelete/<int:id>", methods=["GET"])
def domain_delete(id):
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))

    deldom = domainDelete(id)  # Fetch approved domains for the logged-in company

    flash("Domain deleted successfully!", "success")
    return redirect(url_for('domain_list'))

@app.route("/company/profile", methods=["GET", "POST"])
def profile():
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    profile_details = get_profile_details(session.get('company_id'))

    if request.method == "POST":
        # Handle form submission for updating profile details
        company_name = request.form.get("companyName", "").strip()
        owner_name = request.form.get("ownerName", "").strip()
        company_website = request.form.get("companyWebsite", "").strip()
        contact_number = request.form.get("contactNumber", "").strip()
        company_address = request.form.get("companyAddress", "").strip()
        email_address = request.form.get("emailAddress", "").strip()        
        profile_file = request.files.get("image")
        existing_image = request.form.get("existing_image")
        if profile_file and profile_file.filename:

            # Save the new image            
            if existing_image and existing_image != profile_file.filename:
                old_image_path = os.path.join(app.config['PROFILE_UPLOAD_FOLDER'], existing_image)
                if os.path.exists(old_image_path):
                    os.remove(old_image_path)            

            image_filename = f"com_{session.get('company_id')}_{profile_file.filename}"
            image_path = os.path.join(app.config['PROFILE_UPLOAD_FOLDER'], image_filename)
            profile_file.save(image_path)
            
        else:
            image_filename = existing_image  # Keep the existing image if no new image is uploaded

        profileupdate = update_profile(session.get('company_id'), company_name, owner_name, company_website, contact_number, company_address, email_address, image_filename)
        if profileupdate:
            flash("Profile updated successfully!", "success")
            return redirect(url_for('profile'))
        else:
            flash("Failed to update profile.", "danger")
            return redirect(url_for('profile'))
    return render_template("profile.html", profile_details=profile_details)

@app.route("/company/changePassword", methods=["GET", "POST"])
def change_password():
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    if request.method == "POST":
        currentPassword = request.form.get("currentPassword", "").strip()
        newPassword = request.form.get("newPassword", "").strip()
        confirmPassword = request.form.get("confirmPassword", "").strip()

        passupdate = passwordChange(session.get('company_id'), currentPassword, newPassword, confirmPassword)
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

@app.route("/company/domainUpdateReApprove/<int:domain_id>", methods=["GET", "POST"])
def domain_update_reapprove(domain_id):
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))

    if request.method == "GET":
        domain = get_domain_by_id(domain_id)
        all_domains = get_all_domains()
        if domain:
            return render_template("domainUpdateReApprove.html", domain=domain, all_domains=all_domains)
        else:
            flash("Domain not found!", "danger")
            return redirect(url_for('rejected_domain_list'))

    if request.method == "POST":
        # Handle form submission for updating a domain
        domain_name = request.form.get("domainName", "").strip()
        fees = request.form.get("domainFees", "").strip()
        syllabus_file = request.files.get("domainSyllabus")
        domainReapprove = request.form.get("domainReapprove", "").strip()
        filename = request.form.get("existingSyllabus", "").strip()  # Get the existing syllabus filename        
        if syllabus_file and syllabus_file.filename:
            filename = secure_filename(syllabus_file.filename)
            file_path = os.path.join(app.config['SYLLABUS_UPLOAD_FOLDER'], filename)
            syllabus_file.save(file_path)

        # Update the domain in the database
        update_successful = update_reapprove_domain(domain_id, domain_name, fees, filename, domainReapprove)
        if update_successful:
            flash("Domain updated successfully!", "success")
        else:
            flash("Failed to update domain.", "danger")

        return redirect(url_for('rejected_domain_list'))

@app.route("/company/registeredStudentList")
def registered_student_list():
    if not session.get('company_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    registeredStudents = registeredStudentList()
    return render_template("registeredStudentList.html", registeredStudents=registeredStudents)

@app.context_processor
def inject_profile_details():
    """Make profile details available to all templates"""
    if session.get('company_logged_in') and session.get('company_id'):
        try:
            profile_details = get_profile_details(session.get('company_id'))
            return dict(profile_details=profile_details)
        except:
            return dict(profile_details=None)
    return dict(profile_details=None)

if __name__ == "__main__":
    app.run(debug=True, port=5002, use_reloader=False)