from flask import Flask, render_template, request, redirect
from database import get_connection, create_table, insert_sample_data
from datetime import datetime

app = Flask(__name__)

create_table()
insert_sample_data()

#homepage
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/report", methods=["POST"])
def report_incident():
    department = request.form.get("department","").strip()
    user_role = request.form.get("user_role","").strip()
    category = request.form.get("category","").strip()
    description = request.form.get("description","").strip()
    priority = request.form.get("priority","").strip()
    if not all([department, user_role, category, description, priority]): return "All fields are required.", 400
    valid_departments = ["Reception", "Triage", "Clinician", "Laboratory", "Pharmacy", "Inpatient"]
    valid_priorities = ["Low", "Medium", "High", "Critical"]
    if department not in valid_departments:
        return "Invalid Department.", 400
    if priority not in valid_priorities:
        return "Invalid Priority.", 400
    try:
        connection = get_connection()

        connection.execute("""INSERT INTO incidents (
            incident_date,
            department,
            user_role,
            category,
            description,
            priority, 
            status
        )
        VALUES
        (datetime('now'), ?, ?, ?, ?, ?, ?)
        """, (
        department,
        user_role,
        category,
        description,
        priority,
        "Open"))

        connection.commit()
        return "<h1> Incident reported successfully!</h1>"
    except Exception as error:
        print("Database error:", error)
        return "Unable to report incident. Please try again.", 500
    finally:
        if 'connection' in locals():
            connection.close()

    
@app.route("/dashboard")
def dashboard():
    department = request.args.get("department", "")#reads the department selected
    status = request.args.get("status", "")
    priority = request.args.get("priority", "")
    search = request.args.get("search", "").strip()

    connection = get_connection()

    query = "SELECT * FROM incidents WHERE 1=1"
    parameters = []

    if department:
        query += "AND department = ?"
        parameters.append(department)
    if status:
        query += "AND status = ?"
        parameters.append(status)
    if priority:
        query += "AND priority = ?"
        parameters.append(priority)
    if search:
        query += "AND description LIKE ?"
        parameters.append(f"%{search}%")
    query += " ORDER BY id DESC "

    incidents = connection.execute(query, parameters).fetchall()
    stats = connection.execute("""
    SELECT
    COUNT(*) AS total,
    SUM(CASE WHEN status = 'Open' THEN 1 ELSE 0 END) AS open,
    SUM(CASE WHEN status = 'In Progress' THEN 1 ELSE 0 END) AS in_progress,
    SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END) AS resolved
    FROM incidents """).fetchone()
    department_stats = connection.execute("""
    SELECT department, COUNT(*) AS total
    FROM incidents
    GROUP BY department
    ORDER BY total DESC """).fetchall()
    performance = connection.execute("""
    SELECT
    COUNT(*) AS total,
    SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END) AS resolved
    FROM incidents""").fetchone()

    total = performance["total"]
    resolved = performance["resolved"]
    resolution_rate = (resolved / total * 100)if total > 0 else 0
    average_resolution = connection.execute("""
    SELECT AVG((julianday(date_resolved) - julianday(incident_date)) * 24)
    AS average_hours
    FROM incidents
    WHERE status = 'Resolved'
    AND date_resolved IS NOT NULL""").fetchone()
    average_hours = average_resolution["average_hours"] or 0

    priority_stats = connection.execute("""
    SELECT priority,
    COUNT(*) AS total
    FROM incidents
    GROUP BY priority
    ORDER BY total DESC""").fetchall()

    monthly_stats = connection.execute("""
    SELECT strftime('%Y-%m', incident_date) AS month, COUNT(*) AS total
    FROM incidents
    GROUP BY month
    ORDER BY month ASC""").fetchall()

    department_performance = connection.execute("""
    SELECT department, 
    COUNT(*) AS total,
    SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END) AS resolved
    FROM incidents
    GROUP BY department
    ORDER BY total DESC""")

    department_results = []
    for item in department_performance:
        total = item["total"]
        resolved = item["resolved"]
        resolution_rate = (resolved / total * 100) if total > 0 else 0
        department_results.append({
            "department": item["department"],
            "total": total,
            "resolved": resolved,
            "resolution_rate": round(resolution_rate, 1)
        })
    department_results.sort(key=lambda item:item["resolution_rate"], reverse=True)
    connection.close()



    departments = [
        "Reception",
        "Triage",
        "Clinician",
        "Laboratory",
        "Pharmacy",
        "Inpatient"
    ]
    statuses = ["Open", "In Progress","Resolved", "Closed"]
    priorities = ["Low", "Medium", "High", "Critical"]

    
    return render_template("dashboard.html", 
    incidents=incidents, 
    departments=departments, 
    statuses=statuses, 
    priorities=priorities, 
    selected_department=department, 
    selected_status=status, 
    selected_priority=priority,
    search=search,
    stats=stats,
    department_stats=department_stats,
    resolution_rate=round(resolution_rate, 1),
    average_hours=round(average_hours, 2),
    priority_stats=priority_stats,
    monthly_stats=monthly_stats,
    department_performance=department_performance,
    department_results=department_results)#remember user selection

@app.route("/update_status/<int:incident_id>", methods=["POST"])
def update_status(incident_id):
    new_status = request.form["status"]
    connection = get_connection()
    connection.execute("""
    UPDATE incidents
    SET status = ?
    WHERE id = ?""", (new_status, incident_id))

    connection.commit()
    connection.close()

    return redirect("/dashboard")

@app.route("/manage/<int:incident_id>", methods=["GET", "POST"])
def manage_incident(incident_id):
    connection = get_connection()
    if request.method == "POST":
        assigned_to = request.form["assigned_to"].strip()
        status = request.form["status"]
        resolution = request.form["resolution"].strip()
        if status == "Resolved" and not resolution:
            incident = connection.execute("""SELECT * FROM incidents WHERE id = ?""", (incident_id,)).fetchone()
            connection.close()
            return render_template(
                "manage_incident.html",
                incident=incident,
                error="Resolution notes are required before resolving an incident."), 400
        else:
            date_resolved = None

        if status == "Resolved":
            date_resolved = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        connection.execute("""
        UPDATE incidents
        SET assigned_to = ?, status = ?, resolution = ?, date_resolved = ?
        WHERE id = ?
        """,(assigned_to, status, resolution, date_resolved, incident_id))
        connection.commit()
        connection.close()

        return redirect("/dashboard")

    incident = connection.execute(
        "SELECT * FROM incidents WHERE id = ?", (incident_id,)).fetchone()
    connection.close()
            
    if incident is None:
        return render_template("404.html"), 404
    return render_template("manage_incident.html", incident=incident)
        

if __name__ == "__main__":
    app.run(debug=True)