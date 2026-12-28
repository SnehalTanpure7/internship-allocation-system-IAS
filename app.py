from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Internship Allocation System</title>

    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">

    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body { font-family: 'DM Sans', sans-serif; background: #f7f9fd; color: #203456; }

        /* NAVBAR */
        .navbar {
            min-height: 75px; background: white; display: flex;
            align-items: center; justify-content: space-between;
            padding: 0 8%; box-shadow: 0 3px 18px rgba(30,50,90,.05);
            position: sticky; top: 0; z-index: 100;
        }
        .logo {
            display: flex; align-items: center; gap: 12px;
            font-family: 'Plus Jakarta Sans', sans-serif; font-size: 19px;
            font-weight: 800; color: #203456; text-decoration: none;
        }
        .logo-icon {
            width: 42px; height: 42px; border-radius: 12px;
            background: linear-gradient(135deg,#245eb5,#438de8);
            display: grid; place-items: center; color: white; font-size: 19px;
        }
        .nav-links { display: flex; align-items: center; gap: 35px; }
        .nav-links a {
            text-decoration: none; color: #65748b; font-size: 13px;
            font-weight: 600; transition: .3s;
        }
        .nav-links a:hover { color: #3479d1; }
        .nav-links .nav-btn { background: #2867bd; color: white; padding: 11px 21px; border-radius: 8px; }
        .nav-links .nav-btn:hover { background: #194f9c; color: white; }

        /* HERO SECTION */
        .hero {
            min-height: 475px;
            background: linear-gradient(120deg,#10294d,#1c477e,#2867a8);
            padding: 45px 8%; display: flex; align-items: center;
            justify-content: space-between; gap: 45px;
            overflow: hidden; position: relative;
        }
        .hero::before, .hero::after {
            content: ""; position: absolute; border-radius: 50%;
            border: 1px solid rgba(255,255,255,.10);
        }
        .hero::before { width: 400px; height: 400px; right: -100px; top: -160px; }
        .hero::after { width: 280px; height: 280px; right: 100px; bottom: -180px; }
        .hero-content { width: 50%; max-width: 600px; position: relative; z-index: 2; }
        .hero-tag {
            display: inline-block; color: #c8e1ff; background: rgba(255,255,255,.12);
            padding: 9px 16px; border-radius: 30px; font-size: 11px;
            font-weight: 700; letter-spacing: 1px; margin-bottom: 22px;
        }
        .hero h1 {
            font-family: 'Plus Jakarta Sans', sans-serif; color: white;
            font-size: clamp(32px,4vw,49px); line-height: 1.25;
            font-weight: 800; margin-bottom: 20px;
        }
        .hero h1 span { color: #83c2ff; }
        .hero p { color: #d1dff1; font-size: 14px; line-height: 1.9; max-width: 520px; margin-bottom: 30px; }
        .hero-btn {
            display: inline-flex; align-items: center; gap: 12px; padding: 14px 22px;
            background: white; color: #245eaa; text-decoration: none;
            border-radius: 9px; font-size: 12px; font-weight: 800; transition: .3s;
        }
        .hero-btn:hover { background: #e7f2ff; transform: translateY(-3px); }

        /* IAS IMAGE */
        .hero-visual { width: 45%; max-width: 540px; flex-shrink: 0; position: relative; z-index: 2; }
        .ias-image {
            display: block; width: 100%; height: auto; border-radius: 20px;
            border: 6px solid rgba(255,255,255,.15);
            box-shadow: 0 20px 45px rgba(0,0,0,.30);
        }

        /* PORTAL SECTION */
        .section { padding: 75px 8% 90px; scroll-margin-top: 75px; }
        .section-heading { text-align: center; margin-bottom: 45px; }
        .section-heading span { color: #3479d1; font-size: 11px; font-weight: 800; letter-spacing: 2px; }
        .section-heading h2 {
            font-family: 'Plus Jakarta Sans', sans-serif; color: #203456;
            font-size: 32px; margin: 12px 0; font-weight: 800;
        }
        .section-heading p { color: #8490a3; font-size: 13px; }

        /* PORTAL CARDS */
        .portal-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 25px; }
        .portal-card {
            padding: 30px 27px; border-radius: 19px; position: relative;
            overflow: hidden; transition: .35s; border: 1px solid transparent;
            box-shadow: 0 10px 28px rgba(30,50,90,.07);
        }
        .portal-card::before {
            content: ""; position: absolute; width: 160px; height: 160px;
            border-radius: 50%; right: -65px; top: -65px; background: rgba(255,255,255,.35);
        }
        .portal-card:hover { transform: translateY(-9px); box-shadow: 0 18px 38px rgba(30,50,90,.15); }
        .student { background: linear-gradient(140deg,#e8f2ff,#cbdfff); border-color: #d5e5ff; }
        .department { background: linear-gradient(140deg,#f0eaff,#dcd2ff); border-color: #e2d8ff; }
        .company { background: linear-gradient(140deg,#e2f8f0,#c5eddf); border-color: #d0f0e4; }
        .portal-icon {
            width: 65px; height: 65px; border-radius: 18px; display: grid;
            place-items: center; font-size: 27px; margin-bottom: 25px; background: white;
            box-shadow: 0 7px 17px rgba(30,50,90,.09); transition: .3s;
            position: relative; z-index: 1;
        }
        .portal-card:hover .portal-icon { transform: scale(1.1) rotate(-5deg); }
        .student .portal-icon { color: #3479d1; }
        .department .portal-icon { color: #8063ce; }
        .company .portal-icon { color: #159b7b; }
        .portal-card h3 {
            color: #203456; font-size: 19px; font-weight: 800;
            margin-bottom: 12px; position: relative; z-index: 1;
        }
        .portal-card p {
            font-size: 12px; color: #586d89; line-height: 1.9;
            min-height: 90px; position: relative; z-index: 1;
        }
        .portal-btn {
            display: flex; align-items: center; justify-content: space-between;
            margin-top: 23px; padding: 14px 16px; text-decoration: none; color: white;
            border-radius: 10px; font-size: 11px; font-weight: 700; transition: .3s;
            box-shadow: 0 5px 12px rgba(30,50,90,.10); position: relative; z-index: 1;
        }
        .student .portal-btn { background: linear-gradient(100deg,#2867bd,#4d91e8); }
        .department .portal-btn { background: linear-gradient(100deg,#7052bd,#9277df); }
        .company .portal-btn { background: linear-gradient(100deg,#128a70,#27b392); }
        .portal-btn:hover { filter: brightness(.92); transform: translateY(-2px); }
        .portal-btn i { transition: .3s; }
        .portal-btn:hover i { transform: translateX(5px); }

        /* RESPONSIVE */
        @media (max-width: 950px) {
            .hero { padding: 60px 6%; gap: 25px; }
            .section { padding-left: 6%; padding-right: 6%; }
            .portal-grid { gap: 18px; }
        }

        @media (max-width: 768px) {
            .navbar { padding: 12px 5%; flex-wrap: wrap; gap: 12px; }
            .nav-links { gap: 15px; }
            .nav-links a { font-size: 11px; }
            .hero { flex-direction: column; text-align: center; padding: 55px 7%; }
            .hero-content { width: 100%; }
            .hero p { margin-left: auto; margin-right: auto; }
            .hero-visual { width: 100%; max-width: 420px; }
            .portal-grid { grid-template-columns: 1fr; max-width: 480px; margin: auto; }
            .portal-card p { min-height: auto; }
        }

        @media (max-width: 480px) {
            .navbar { min-height: 70px; }
            .logo { font-size: 15px; }
            .logo-icon { width: 36px; height: 36px; }
            .nav-links { width: 100%; justify-content: space-between; gap: 8px; }
            .nav-links a { font-size: 10px; }
            .nav-links .nav-btn { padding: 9px 12px; }
            .hero { padding: 50px 6%; }
            .hero h1 { font-size: 32px; }
            .section { padding: 55px 6%; }
            .section-heading h2 { font-size: 26px; }
            .portal-card { padding: 25px 22px; }
        }

        /* UI UPGRADE */
        .navbar { background: rgba(255,255,255,.9); backdrop-filter: blur(12px); }
        .hero {
            min-height: calc(100vh - 75px);
            background: radial-gradient(circle at 85% 20%, rgba(96,165,250,.35), transparent 40%),
                        radial-gradient(circle at 10% 90%, rgba(129,99,206,.30), transparent 40%),
                        linear-gradient(120deg,#0b1f3f,#173f73,#245f9f);
        }
        .hero h1 { font-size: clamp(34px,3.9vw,54px); line-height: 1.15; }
        .hero h1 span { color: #9fd0ff; }
        .hero p { font-size: 16px; }
        .hero-btn { font-size: 14px; box-shadow: 0 12px 28px rgba(0,0,0,.25); }
        .hero-content { animation: rise .7s ease both; }
        .hero-visual { animation: rise .7s ease .15s both; }
        
        .portal-card h3 { font-size: 21px; }
        .portal-card p { font-size: 14px; }
        .portal-btn { font-size: 13px; }
        @keyframes rise { from { opacity: 0; transform: translateY(24px); } to { opacity: 1; transform: none; } }

        /* FOOTER */
        .footer { background: #0b1f3f; color: #b8c8e0; text-align: center; padding: 28px 8%; font-size: 13px; }
        @media (max-width: 768px) { .hero { min-height: auto; } }
        @media (max-width: 480px) {
            .hero h1 { font-size: 32px; }
        }
        @media (prefers-reduced-motion: reduce) {
            html { scroll-behavior: auto; }
            * { animation: none !important; transition: none !important; }
        }
    </style>
</head>

<body>

    <!-- NAVBAR -->
    <nav class="navbar">
        <a href="#" class="logo">
            <div class="logo-icon"><i class="fas fa-graduation-cap"></i></div>
            <span>IAS Portal</span>
        </a>
        <div class="nav-links">
            <a href="#">Home</a>
            <a href="#portals">Portals</a>
            <a href="#portals" class="nav-btn">Get Started</a>
        </div>
    </nav>

    <!-- HERO SECTION -->
    <section class="hero">
        <div class="hero-content">
            <div class="hero-tag">
                <i class="fas fa-briefcase"></i>
                &nbsp; INTERNSHIP ALLOCATION SYSTEM
            </div>
            <h1>Connecting Talent<br>With <span>Opportunities.</span></h1>
            <p>
                A centralized platform that connects students,
                companies and departments for a smooth and
                organized internship registration process.
            </p>
            <a href="#portals" class="hero-btn">
                Explore Portals <i class="fas fa-arrow-right"></i>
            </a>
        </div>

        <div class="hero-visual">
            <img src="{{ url_for('static', filename='images/ias-banner.webp') }}"
                 alt="Internship Allocation System"
                 class="ias-image">
        </div>
    </section>

    <!-- PORTAL SECTION -->
    <section class="section" id="portals">
        <div class="section-heading">
            <span>ACCESS YOUR ACCOUNT</span>
            <h2>Choose Your Portal</h2>
            <p>Select your role to continue to the respective dashboard.</p>
        </div>

        <div class="portal-grid">

            <div class="portal-card student">
                <div class="portal-icon"><i class="fas fa-user-graduate"></i></div>
                <h3>Student Portal</h3>
                <p>
                    Explore department-approved internship opportunities,
                    view company details and register for suitable internships.
                </p>
                <a href="http://127.0.0.1:5003/student/login" class="portal-btn">
                    Login as Student <i class="fas fa-arrow-right"></i>
                </a>
            </div>

            <div class="portal-card department">
                <div class="portal-icon"><i class="fas fa-building-columns"></i></div>
                <h3>Department Portal</h3>
                <p>
                    Verify company registrations, approve or reject
                    opportunities and track student registrations.
                </p>
                <a href="http://127.0.0.1:5001/department/login" class="portal-btn">
                    Login as Department <i class="fas fa-arrow-right"></i>
                </a>
            </div>

            <div class="portal-card company">
                <div class="portal-icon"><i class="fas fa-building"></i></div>
                <h3>Company Portal</h3>
                <p>
                    Register your company and submit internship
                    opportunities for department verification.
                </p>
                <a href="http://127.0.0.1:5002/company/login" class="portal-btn">
                    Login as Company <i class="fas fa-arrow-right"></i>
                </a>
            </div>

        </div>
    </section>

    <footer class="footer">Internship Allocation System <p>© 2026 IAS. All Rights Reserved.</p></footer>

</body>
</html>
"""


@app.route('/')
def home():
    return render_template_string(HTML)


if __name__ == '__main__':
    app.run(debug=True, port=5000)