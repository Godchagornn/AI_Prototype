from flask import Flask, flash, redirect, request, render_template, make_response, url_for
import json
import sys

app = Flask(__name__)

@app.route("/")
def helloworld():
    return "Hello, World!"

@app.route("/name")
def name():
    return "Godchagorn Kitima ID:672110132"

@app.route("/showhtmlresponse")
def showhtmlresponse():
    return """
    <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Resume | Godchagorn Kitima</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #1e293b;
            --accent: #2563eb;
            --text-main: #334155;
            --text-muted: #64748b;
            --bg: #f8fafc;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg);
            color: var(--text-main);
            line-height: 1.6;
            padding: 40px 20px;
        }

        .resume-card {
            background: white;
            max-width: 850px;
            margin: 0 auto;
            border-radius: 8px;
            box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
            overflow: hidden;
            display: flex;
        }

        /* Sidebar */
        .sidebar {
            width: 30%;
            background-color: var(--primary);
            color: white;
            padding: 40px 25px;
        }

        .sidebar h2 {
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 15px;
            color: #94a3b8;
            border-bottom: 1px solid #334155;
            padding-bottom: 5px;
        }

        .contact-item { margin-bottom: 20px; font-size: 13px; }
        .contact-item p { word-break: break-all; color: #cbd5e1; }
        .contact-item strong { display: block; color: white; margin-bottom: 4px; }

        .skill-tag {
            display: inline-block;
            background: #334155;
            padding: 4px 10px;
            border-radius: 4px;
            font-size: 12px;
            margin: 0 4px 8px 0;
        }

        /* Main Content */
        .main {
            width: 70%;
            padding: 40px;
        }

        .header h1 {
            font-size: 32px;
            color: var(--primary);
            font-weight: 700;
        }

        .header .title {
            color: var(--accent);
            font-weight: 600;
            font-size: 18px;
            margin-bottom: 20px;
        }

        section { margin-bottom: 30px; }
        section h2 {
            font-size: 18px;
            color: var(--primary);
            margin-bottom: 15px;
            display: flex;
            align-items: center;
        }
        section h2::after {
            content: "";
            flex: 1;
            height: 1px;
            background: #e2e8f0;
            margin-left: 15px;
        }

        .summary { font-size: 14px; color: var(--text-main); }

        .item { margin-bottom: 20px; }
        .item-header { display: flex; justify-content: space-between; align-items: baseline; }
        .item-title { font-weight: 700; color: var(--primary); font-size: 16px; }
        .item-subtitle { color: var(--accent); font-weight: 600; font-size: 14px; }
        .item-date { font-size: 12px; color: var(--text-muted); }
        
        ul { padding-left: 18px; margin-top: 8px; }
        li { font-size: 13.5px; color: var(--text-muted); margin-bottom: 4px; }

        @media (max-width: 768px) {
            .resume-card { flex-direction: column; }
            .sidebar, .main { width: 100%; }
        }
    </style>
</head>
<body>

    <div class="resume-card">
        <aside class="sidebar">
            <h2>Contact</h2>
            <div class="contact-item">
                <strong>Phone</strong>
                <p>093-243-1253</p>
            </div>
            <div class="contact-item">
                <strong>Email</strong>
                <p>pan.godchagorn2548@gmail.com</p>
            </div>
            <div class="contact-item">
                <strong>Portfolio</strong>
                <p>godchagorn-kitima-portfolio.netlify.app</p>
            </div>

            <h2>Design Skills</h2>
            <div style="margin-bottom: 25px;">
                <span class="skill-tag">UX/UI Design</span>
                <span class="skill-tag">Design Thinking</span>
                <span class="skill-tag">User Research</span>
                <span class="skill-tag">Persona Mapping</span>
                <span class="skill-tag">User Journey (HEART)</span>
                <span class="skill-tag">Wireframing</span>
                <span class="skill-tag">Prototyping</span>
                <span class="skill-tag">Design Systems</span>
            </div>

            <h2>Tools</h2>
            <div>
                <span class="skill-tag">Figma</span>
                <span class="skill-tag">FigJam</span>
                <span class="skill-tag">Adobe Illustrator</span>
                <span class="skill-tag">GitHub</span>
                <span class="skill-tag">Jira</span>
            </div>
        </aside>

        <main class="main">
            <header class="header">
                <h1>Godchagorn Kitima</h1>
                <div class="title">Aspiring UX/UI Designer & System Analyst</div>
            </header>

            <section>
                <h2>About Me</h2>
                <p class="summary">
                    A Digital Industry Integration (DII) student at Chiang Mai University with a strong foundation in user-centered design and system architecture. Proficient in end-to-end UX processes, from requirement elicitation to high-fidelity prototyping. Eager to apply technical skills in a professional, collaborative environment.
                </p>
            </section>

            <section>
                <h2>Projects</h2>
                <div class="item">
                    <div class="item-header">
                        <span class="item-title">CMU ShareCycle</span>
                        <span class="item-date">2025</span>
                    </div>
                    <div class="item-subtitle">1st Place - Better CMU Pitching & Hackathon</div>
                    <ul>
                        <li>Led UX/UI Design for a reuse and exchange platform within CMU campus.</li>
                        <li>Designed user flows and information architecture focused on transparency and trust.</li>
                        <li>Implemented CMU Account authentication and QR code transaction systems.</li>
                    </ul>
                </div>

                <div class="item">
                    <div class="item-header">
                        <span class="item-title">Good Night Hostel Management System</span>
                    </div>
                    <div class="item-subtitle">Business & System Analyst</div>
                    <ul>
                        <li>Analyzed business requirements for a hostel management system in Chiang Mai.</li>
                        <li>Designed backend management dashboards and reporting modules.</li>
                        <li>Translated complex business logic into technical URS/SRS documentation.</li>
                    </ul>
                </div>
            </section>

            <section>
                <h2>Education</h2>
                <div class="item">
                    <div class="item-header">
                        <span class="item-title">Chiang Mai University</span>
                        <span class="item-date">2024 - Present</span>
                    </div>
                    <p style="font-size: 14px; font-weight: 600;">Bachelor of Science in Digital Industry Integration (DII)</p>
                    <p style="font-size: 13px; color: var(--text-muted);">College of Arts, Media and Technology (CAMT) | GPA: 3.33 </p>
                </div>
                <div class="item">
                    <div class="item-header">
                        <span class="item-title">CRPAO School</span>
                        <span class="item-date">2022 - 2024</span>
                    </div>
                    <p style="font-size: 13px; color: var(--text-muted);">Software Engineering Program (SEP) | GPA: 3.99 </p>
                </div>
            </section>
        </main>
    </div>

</body>
</html>
"""

@app.route('/receive_get',methods=['GET']) 
def web_service_API_GET():

    msg = request.args.get('msg')
    name = request.args.get('name')
    
    print(f'the input message from GET is {msg} from {name}.')
    
    return f'{msg} from {name} received!'

@app.route('/request_POST',methods=['POST']) 
def web_service_API_POST():

        payload = request.data.decode("utf-8")
        inmessage = json.loads(payload)
        print(inmessage)
        json_data = json.dumps({'y': 'POST received!'})
        return json_data


if __name__ == "__main__":
    app.run(host='localhost', port=5001, debug=True)