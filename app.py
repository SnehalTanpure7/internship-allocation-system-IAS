
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():

    return render_template_string("""
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Internship Allocation System</title>

    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

    <style>

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Poppins', sans-serif;
            background: #f5f6fc;
            color: #20233a;
        }

        /* NAVBAR */

        .navbar {
            height: 75px;
            background: white;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 8%;
            box-shadow: 0 3px 20px rgba(0,0,0,0.05);
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 12px;
            font-size: 22px;
            font-weight: 700;
            color: #27336b;
        }

        .logo-icon {
            background: linear-gradient(135deg, #5265e8, #8755d9);
            color: white;
            padding: 9px 13px;
            border-radius: 12px;
        }

        .nav-text {
            color: #777b91;
            font-size: 13px;
        }

        /* WELCOME SECTION */

        .hero {
            margin: 25px 8% 0;
            padding: 32px 25px;
            text-align: center;
            border-radius: 18px;

            background: linear-gradient(
                120deg,
                #dceff2,
                #e9f3f7
            );

            border: 1px solid #d7e9ed;
        }

        .hero-tag {
            display: inline-block;
            background: #d0e8ec;
            color: #287887;
            padding: 6px 15px;
            border-radius: 25px;
            font-size: 11px;
            font-weight: 600;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }

        .hero h1 {
            font-size: 29px;
            font-weight: 700;
            color: #263b59;
            margin-bottom: 8px;
        }

        .hero p {
            font-size: 13px;
            color: #687b89;
            line-height: 1.8;
            max-width: 650px;
            margin: auto;
        }

        /* PORTAL SECTION */

        .section {
            padding: 43px 8% 55px;
            text-align: center;
        }

        .section-label {
            color: #5265e8;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 2px;
            margin-bottom: 9px;
        }

        .section h2 {
            font-size: 27px;
            color: #24294f;
            margin-bottom: 9px;
        }

        .section-subtitle {
            color: #85889c;
            font-size: 14px;
            margin-bottom: 32px;
        }

        /* CARDS */

        .cards {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
            align-items: stretch;
        }

        .card {
            background: white;
            border-radius: 18px;
            text-align: left;
            border: 1px solid #ececf5;
            box-shadow: 0 8px 30px rgba(41,44,91,0.05);
            transition: all 0.3s ease;
            overflow: hidden;
        }

        .card:hover {
            transform: translateY(-7px);
            box-shadow: 0 16px 35px rgba(41,44,91,0.12);
        }

        .card-top {
            height: 5px;
        }

        .student .card-top {
            background: #4d75e8;
        }

        .department .card-top {
            background: #8957d2;
        }

        .company .card-top {
            background: #13b89a;
        }

        .card-content {
            padding: 30px 25px;
        }

        .card-icon {
            width: 65px;
            height: 65px;
            border-radius: 18px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 30px;
            margin-bottom: 23px;
        }

        .student .card-icon {
            background: #edf1ff;
        }

        .department .card-icon {
            background: #f3edff;
        }

        .company .card-icon {
            background: #e7faf5;
        }

        .card h3 {
            color: #25294d;
            font-size: 21px;
            margin-bottom: 12px;
        }

        .card p {
            color: #85889c;
            font-size: 13px;
            line-height: 1.8;
            min-height: 72px;
            margin-bottom: 24px;
        }

        .card-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 12px;
            width: 100%;
            text-decoration: none;
            padding: 13px;
            border-radius: 10px;
            font-size: 13px;
            font-weight: 600;
            color: white;
            transition: 0.3s;
        }

        .student .card-btn {
            background: #4d75e8;
        }

        .department .card-btn {
            background: #8957d2;
        }

        .company .card-btn {
            background: #13b89a;
        }

        .card-btn:hover {
            filter: brightness(0.92);
        }

        /* ABOUT SECTION */

        .about {
            margin: 0 8% 45px;
            background: white;
            padding: 20px 25px;
            border-radius: 12px;
            border-left: 4px solid #17a2b8;
            box-shadow: 0 5px 20px rgba(41,44,91,0.04);
            text-align: left;
        }

        .about h3 {
            color: #263b59;
            font-size: 16px;
            margin-bottom: 7px;
        }

        .about p {
            color: #85889c;
            font-size: 13px;
            line-height: 1.8;
        }

        /* FOOTER */

        footer {
            background: #20284f;
            color: #c9cce0;
            padding: 23px;
            text-align: center;
            font-size: 12px;
            line-height: 1.9;
        }

        footer strong {
            color: white;
        }

        /* RESPONSIVE */

        @media (max-width: 900px) {

            .cards {
                grid-template-columns: repeat(2, 1fr);
            }

        }

        @media (max-width: 600px) {

            .navbar {
                padding: 0 5%;
            }

            .logo {
                font-size: 18px;
            }

            .nav-text {
                display: none;
            }

            .hero {
                margin: 20px 5% 0;
                padding: 28px 18px;
            }

            .hero h1 {
                font-size: 24px;
            }

            .section {
                padding: 35px 5%;
            }

            .section h2 {
                font-size: 23px;
            }

            .cards {
                grid-template-columns: 1fr;
            }

            .about {
                margin-left: 5%;
                margin-right: 5%;
            }

        }

    </style>
</head>

<body>

    <!-- NAVBAR -->

    <nav class="navbar">

        <div class="logo">

            <span class="logo-icon">IAS</span>

            <span>Internship Portal</span>

        </div>

        <div class="nav-text">
            Academic Year 2026–2027
        </div>

    </nav>


    <!-- WELCOME SECTION -->

    <section class="hero">

        <div class="hero-tag">
            INTERNSHIP ALLOCATION SYSTEM
        </div>

        <h1>Welcome to IAS Portal</h1>

        <p>
            Connecting Students, Companies and Departments
            through one integrated internship management platform.
            Manage internship activities easily from one place.
        </p>

    </section>


    <!-- PORTAL CARDS -->

    <section class="section">

        <div class="section-label">
            GET STARTED
        </div>

        <h2>Choose Your Portal</h2>

        <p class="section-subtitle">
            Select your role to access the respective dashboard.
        </p>


        <div class="cards">


            <!-- STUDENT - LEFT -->

            <div class="card student">

                <div class="card-top"></div>

                <div class="card-content">

                    <div class="card-icon">
                        🎓
                    </div>

                    <h3>Student Portal</h3>

                    <p>
                        Explore approved internship opportunities,
                        view company details and register for
                        your preferred internships.
                    </p>

                    <a href="http://127.0.0.1:5003/student/login"
                       class="card-btn">

                        Login as Student →

                    </a>

                </div>

            </div>


            <!-- DEPARTMENT - MIDDLE -->

            <div class="card department">

                <div class="card-top"></div>

                <div class="card-content">

                    <div class="card-icon">
                        👨‍💼
                    </div>

                    <h3>Department Portal</h3>

                    <p>
                        Manage company registrations, review
                        internship requests, approve opportunities
                        and track student registrations.
                    </p>

                    <a href="http://127.0.0.1:5001/department/login"
                       class="card-btn">

                        Login as Department →

                    </a>

                </div>

            </div>


            <!-- COMPANY - RIGHT -->

            <div class="card company">

                <div class="card-top"></div>

                <div class="card-content">

                    <div class="card-icon">
                        🏢
                    </div>

                    <h3>Company Portal</h3>

                    <p>
                        Register your company, submit internship
                        details and manage internship opportunities
                        for students.
                    </p>

                    <a href="http://127.0.0.1:5002/company/login"
                       class="card-btn">

                        Login as Company →

                    </a>

                </div>

            </div>


        </div>

    </section>


    <!-- ABOUT IAS -->



    <!-- FOOTER -->

    <footer>

        <strong>Internship Allocation System</strong>

        <br>

        Academic Year 2026–2027

        <br>

        © 2026 IAS. All Rights Reserved.

    </footer>


</body>
</html>
""")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
