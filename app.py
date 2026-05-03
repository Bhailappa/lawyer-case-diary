from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DATABASE = 'cases.db'

def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with app.app_context():
        db = get_db()
        db.execute('''CREATE TABLE IF NOT EXISTS cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parties TEXT NOT NULL,
            case_no TEXT,
            next_date TEXT,
            action TEXT,
            case_type TEXT NOT NULL
        )''')
        db.commit()

        # Check if data exists
        cur = db.execute('SELECT COUNT(*) FROM cases')
        if cur.fetchone()[0] == 0:
            # Insert initial data
            current_cases = [
                ("Sai Krishna", "Crime No. 0592/2025", "", "", "current"),
                ("Shreekant", "CRL.P/12723/2025", "", "", "current"),
                ("Ameeth", "CRL.P NO: 15722/2025", "", "", "current"),
                ("Kashipathi", "EA/135/2025", "17.04.2026", "", "current"),
                ("Xavier", "CC/362/2025", "17.04.2026", "", "current"),
                ("S J Santhosh", "CC/54/2026", "18.04.2026", "", "current"),
                ("Vivek Sharma", "CC/137/2026", "18.04.2026", "", "current"),
                ("Pius", "CC/138/2026", "18.04.2026", "", "current"),
                ("Manoj Kumar", "OS/7215/2023", "22.04.2026", "", "current"),
                ("Nellore Venkatesh", "CC/32/2025", "22.04.2026", "", "current"),
                ("Amith Vs Sahana", "CC/2577/2025", "22.04.2026", "", "current"),
                ("Amith Vs Babendra", "CC/161/2025", "22.04.2026", "", "current"),
                ("Ayursh Technologies", "CC/221/2025", "23.04.2026", "", "current"),
                ("Micro Mould", "OS/9174/2025", "24.04.2026", "", "current"),
                ("Roby-Camera Case", "OS/1790/2025", "25.04.2026", "", "current"),
                ("Anuj Sharma", "CC/184/2025", "27.04.2026", "", "current"),
                ("Subham", "CC/185/2025", "27.04.2026", "", "current"),
                ("Roby-Iron Grill", "OS/6955/2025", "29.04.2026", "", "current"),
                ("Bharath Cheluvaraju", "CC/241 /2025", "29.04.2026", "", "current"),
                ("Red On", "CC/28021/2025", "29.04.2026", "", "current"),
                ("Puspen Maity", "FA/1106/2025", "05.05.2026", "", "current"),
                ("Shailendra Kumar", "EA.NO/61/2025", "08.05.2026", "", "current"),
                ("Vishal", "MVC/97/2025", "08.05.2026", "", "current"),
                ("Mr. Saravana Kumar E", "EA/61/2025", "18.05.2026", "", "current"),
                ("Pooja Joshi", "PCR/45412/2025", "03.06.2026", "", "current"),
                ("Pooja Joshi", "CC/9415/2025", "03.06.2026", "", "current"),
                ("Roby- Misc", "MISC/445/2025", "04.06.2026", "", "current"),
                ("B K Srinivasa", "OS/942/2025", "05.06.2026", "", "current"),
                ("Priyanka Gupta", "MC/2808/2024", "08.06.2026", "", "current"),
                ("Gangesh", "O.S/5700/2025", "19.06.2026", "", "current"),
                ("Rajesab Vs Basappa", "Rev A/504/2024", "23.06.2026", "", "current"),
                ("Red On Vs Mallikarjun", "PCR/7191/2025", "25.06.2026", "", "current"),
                ("Red On Vs Aptel", "PCR/7193/2025", "25.06.2026", "", "current"),
                ("Red On Vs Venkates", "PCR/7201/2025", "25.06.2026", "", "current"),
                ("Red On vs Bethal", "PCR/7205/2025", "25.06.2026", "", "current"),
                ("Red On Vs UltraPower", "PCR/7208/2025", "25.06.2026", "", "current"),
                ("Red On Vs Sri Sai Auto", "PCR/7195/2025", "25.06.2026", "", "current"),
                ("Amith Vs Sunitha", "CC/3204/2025", "30.06.2026", "", "current")
            ]
            new_cases = [
                ("Jignasa", "", "", "", "new"),
                ("Mouna", "", "", "", "new"),
                ("Parth Counsel", "", "", "", "new"),
                ("Vismay Rajanna", "", "", "", "new"),
                ("Roseline-2", "", "", "", "new"),
                ("Devika", "", "", "", "new"),
                ("Raji", "", "", "", "new"),
                ("Money recovery Tamil Nadi", "", "", "", "new"),
                ("Manojkumar", "", "", "", "new"),
                ("Siddu Office", "", "", "", "new"),
                ("Shashank", "", "", "", "new"),
                ("P Prakash", "", "", "", "new"),
                ("Manjula Transfer Petition", "", "", "", "new"),
                ("Nithin Agarwal", "", "", "", "new"),
                ("Chinny Chequ Bounce", "", "", "", "new"),
                ("Rudragouda Patil", "", "", "", "new"),
                ("Anuj Sharma PIM", "", "", "", "new"),
                ("Yusuf alli", "", "", "", "new"),
                ("Kannan Swaminathan", "CRL.P NO: 104606/2025", "", "Supreme court", "new"),
                ("Hanumanth", "", "", "", "new"),
                ("Ravi Metri", "", "", "", "new"),
                ("Nagabhushanam", "", "", "", "new")
            ]
            db.executemany('INSERT INTO cases (parties, case_no, next_date, action, case_type) VALUES (?, ?, ?, ?, ?)', current_cases + new_cases)
            db.commit()

@app.route('/cases', methods=['GET'])
def get_cases():
    case_type = request.args.get('type')
    db = get_db()
    if case_type:
        cur = db.execute('SELECT * FROM cases WHERE case_type = ?', (case_type,))
    else:
        cur = db.execute('SELECT * FROM cases')
    cases = cur.fetchall()
    return jsonify([dict(row) for row in cases])

@app.route('/cases', methods=['POST'])
def add_case():
    data = request.get_json()
    parties = data.get('parties')
    case_no = data.get('case_no', '')
    next_date = data.get('next_date', '')
    action = data.get('action', '')
    case_type = data.get('case_type')
    if not parties or not case_type:
        return jsonify({'error': 'Parties and case_type required'}), 400
    db = get_db()
    db.execute('INSERT INTO cases (parties, case_no, next_date, action, case_type) VALUES (?, ?, ?, ?, ?)',
               (parties, case_no, next_date, action, case_type))
    db.commit()
    return jsonify({'message': 'Case added'}), 201

@app.route('/')
def index():
    return send_from_directory('.', 'case-diary.html')

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)