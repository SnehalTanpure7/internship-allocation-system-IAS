from flask import Flask, render_template, request, session, redirect, url_for, flash, send_from_directory
import os
from werkzeug.utils import secure_filename
from pathlib import Path
app = Flask(__name__)
app.secret_key = 'my-super-secret-key-2026'
from functions import check_student_login, approvedCompanyList, approvedDomainList, all_companies_with_domains, registerme, get_registration_status, approvedCompanyCount, passwordChange, get_profile_details, update_profile  

# Company's own folder (for profile images)
COMPANY_BASE_DIR = Path(__file__).resolve().parent

# IAS root folder (for shared syllabus)
IAS_BASE_DIR = Path(__file__).resolve().parent.parent

# ===== FOLDER CONFIGURATION =====
# Syllabus - Shared folder (common for all modules)
SHARED_SYLLABUS_FOLDER = os.path.join(IAS_BASE_DIR, 'shared_folder', 'syllabus')

app.config['SYLLABUS_UPLOAD_FOLDER'] = SHARED_SYLLABUS_FOLDER

# Profile images - Company's own folder
PROFILE_UPLOAD_FOLDER = os.path.join(COMPANY_BASE_DIR, 'static', 'profile')
os.makedirs(PROFILE_UPLOAD_FOLDER, exist_ok=True)

app.config['PROFILE_UPLOAD_FOLDER'] = PROFILE_UPLOAD_FOLDER

@app.route("/student/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        mobileNumber = request.form.get("mobileNumber", "").strip()
        password = request.form.get("password", "").strip()

        student = check_student_login(mobileNumber, password)
        if student:
            # Store student information in session
            session['student_logged_in'] = True
            session['student_id'] = student['id']  # Assuming the 'id' key is the student ID
            session['student_name'] = student['studentName']  # Assuming the 'name' key is the student name
            flash("Login successful!", "success")
            return redirect(url_for('index'))  # Redirect to the index page after successful login
        else:
            flash("Invalid mobile number or password!", "danger")
            return redirect(url_for('login'))  # Redirect back to login page on failure
    return render_template("login.html")

@app.route("/student/index")
def index():
    if not session.get('student_logged_in'):
        flash("Please login first!", "warning")
        return redirect(url_for('login'))
    total_approved_companies = approvedCompanyCount()
    registeredStatus = get_registration_status(session['student_id'])
    return render_template("index.html", registeredStatus=registeredStatus, total_approved_companies=total_approved_companies)

@app.route("/student/approvedCompanyList")
def approved_CompanyList():
    if not session.get('student_logged_in'):
        flash("Please login first!", "warning")
        return redirect(url_for('login'))
    approved_companies = approvedCompanyList()  # Fetch the list of approved companies from the database
    return render_template("approvedCompanyList.html", approved_companies=approved_companies)

@app.route("/student/approvedDomainList", methods=["GET", "POST"])
def approved_DomainList():
    if not session.get('student_logged_in'):
        flash("Please login first!", "warning")
        return redirect(url_for('login'))

    # Get filter parameters from URL
    company_id = request.args.get('companyName', '')
    domain_id = request.args.get('domainName', '')
    # Fetch the list of approved domains from the database
    approved_domains = approvedDomainList()
    approved_companies = approvedCompanyList()
    all_company_with_domains = all_companies_with_domains(company_id=company_id, domain_id=domain_id)
    registeredStatus = get_registration_status(session['student_id'])
    return render_template("approvedDomainList.html", approved_domains=approved_domains, approved_companies=approved_companies, all_companies_with_domains=all_company_with_domains, registeredStatus=registeredStatus)

@app.route("/student/download-syllabus/<filename>")
def download_syllabus(filename):
    """Download syllabus from shared folder"""
    return send_from_directory(SHARED_SYLLABUS_FOLDER, filename)

@app.route("/student/registerDomain", methods=["POST"])
def register_domain():
    if not session.get('student_logged_in'):
        flash("Please login first!", "warning")
        return redirect(url_for('login'))

    registerid = request.form.get("registerid")

    registeredid = registerme(session['student_id'], registerid)
    if registeredid:
        flash("Successfully registered for the domain!", "success")
        return redirect(url_for('index'))    
    return redirect(url_for('approved_DomainList'))

@app.route("/student/allocatedCompany")
def allocated_company():
    if not session.get('student_logged_in'):
        flash("Please login first!", "warning")
        return redirect(url_for('login'))
    registeredRecord = get_registration_status(session['student_id'])
    return render_template("allocatedCompany.html", allocatedcompany=registeredRecord)

@app.route("/student/logout")
def logout():
    session.pop('student_logged_in', None)
    session.pop('student_id', None)
    session.pop('student_name', None)
    return redirect(url_for('login'))

@app.route("/student/changePassword", methods=["GET", "POST"])
def change_password():
    if not session.get('student_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    if request.method == "POST":
        currentPassword = request.form.get("currentPassword", "").strip()
        newPassword = request.form.get("newPassword", "").strip()
        confirmPassword = request.form.get("confirmPassword", "").strip()

        passupdate = passwordChange(session.get('student_id'), currentPassword, newPassword, confirmPassword)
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


@app.route("/student/profile", methods=["GET", "POST"])
def profile():
    if not session.get('student_logged_in'):
        flash("Please login first!", "danger")
        return redirect(url_for('login'))
    profile_details = get_profile_details(session.get('student_id'))

    if request.method == "POST":
        # Handle form submission for updating profile details               
        profile_file = request.files.get("image")
        existing_image = request.form.get("existing_image")
        if profile_file and profile_file.filename:

            # Save the new image            
            if existing_image and existing_image != profile_file.filename:
                old_image_path = os.path.join(app.config['PROFILE_UPLOAD_FOLDER'], existing_image)
                if os.path.exists(old_image_path):
                    os.remove(old_image_path)            

            image_filename = f"stud_{session.get('student_id')}_{profile_file.filename}"
            image_path = os.path.join(app.config['PROFILE_UPLOAD_FOLDER'], image_filename)
            profile_file.save(image_path)            
        else:
            image_filename = existing_image  # Keep the existing image if no new image is uploaded

        profileupdate = update_profile(session.get('student_id'), image_filename)
        if profileupdate:
            flash("Profile updated successfully!", "success")
            return redirect(url_for('profile'))
        else:
            flash("Failed to update profile.", "danger")
            return redirect(url_for('profile'))
    return render_template("profile.html", profile_details=profile_details)

@app.context_processor
def inject_profile_details():
    """Make profile details available to all templates"""
    if session.get('student_logged_in') and session.get('student_id'):
        try:
            profile_details = get_profile_details(session.get('student_id'))
            return dict(profile_details=profile_details)
        except:
            return dict(profile_details=None)
    return dict(profile_details=None)

# ===== IASI CHATBOT =====
from flask import jsonify
from dotenv import load_dotenv
from google import genai

load_dotenv(IAS_BASE_DIR / ".env")

@app.route("/student/chatbot", methods=["POST"])
def chatbot():
    if not session.get('student_logged_in'):
        return jsonify(reply="Please login first!"), 401

    message = (request.get_json(silent=True) or {}).get("message", "").strip()
    if not message:
        return jsonify(reply="Kuch to likhiye 🙂"), 400

    try:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message,
            config={"system_instruction":
                    "You are IASI, an assistant for a student internship portal. "
                    "Always reply in the same language and script as the user's "
                    "latest message. For example, Hinglish gets Hinglish, Marathi "
                    "gets Marathi, English gets English. If the language is unclear, "
                    "reply in English. Keep answers short, in plain text."}
        )
        return jsonify(reply=response.text)
    except Exception as e:
        print("Gemini error:", e)
        return jsonify(reply="Sorry, I can't answer right now. Please try again later."), 500

if __name__ == "__main__":
    app.run(debug=True, port=5003 ,use_reloader=False)