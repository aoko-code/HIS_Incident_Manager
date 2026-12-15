# HIS Incident Manager
### Health Information System Support and Analytics Platform

## 1. Project Overview

HIS Incident Manager is a web-based application developed to support the reporting, tracking, management and analysis of technical incidents within a Health Information System (HIS) environment.

The application provides a central platform for recording system issues, assigning incidents to support personnel, monitoring resolution progress and analysing support performance.

The project is designed as a practical demonstration of software development, database management and health information systems support skills.
## Application Screenshots

### Home Page – Incident Reporting
![Incident Reporting](screenshots/homepage.png)

### Dashboard – Incident Overview
![Incident Dashboard](screenshots/reportedincidents.png)

### Incident Management
![Manage Incident](screenshots/manageIncident.png)

### Analytics and Performance
![Incident Analytics](screenshots/summarycards.png)

## 2. Project Objectives

- Simplify HIS incident reporting and tracking.
- Improve visibility of unresolved system issues.
- Support incident assignment and resolution monitoring.
- Analyse incident distribution across departments.
- Monitor incident resolution performance.
- Generate insights that support better technical support management.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Interactive visualisations |
| Chart.js | Dashboard charts |
| SQL | Data retrieval and analysis |

## 4. Key Features

- Incident reporting and input validation.
- Incident assignment and status management.
- Incident search and filtering.
- Dashboard summary statistics.
- Incident distribution by department.
- Priority distribution analysis.
- Average incident resolution time.
- Monthly incident trends.
- Department resolution-rate comparison.
- Database error handling.

## 5. Analytics and Reporting

The application provides analytical indicators including:

- Total incidents reported.
- Open, in-progress and resolved incidents.
- Average incident resolution time.
- Incident distribution by priority.
- Monthly incident reporting trends.
- Department-level resolution rates.


## 6. Database Design

The application uses SQLite as its relational database management system.

### Database Table: incidents

The `incidents` table stores information about reported HIS technical incidents, including reporting details, classification, assignment and resolution information.

| Column | Data Type | Constraint / Purpose |
|---|---|---|
| id | INTEGER | Primary Key, Auto Increment |
| incident_date | TEXT | NOT NULL |
| department | TEXT | NOT NULL |
| user_role | TEXT | NOT NULL |
| category | TEXT | NOT NULL |
| description | TEXT | NOT NULL |
| priority | TEXT | NOT NULL |
| status | TEXT | Default: Open |
| assigned_to | TEXT | Nullable |
| resolution | TEXT | Nullable |
| date_resolved | TEXT | Nullable |

### Database Design Considerations

- A unique primary key identifies every incident.
- Required fields are protected using NOT NULL constraints.
- New incidents are assigned an initial status of Open.
- Assignment and resolution fields can remain empty until an incident is processed.
- Date and time values are stored in a consistent text format to support time-based calculations and reporting.

## 7. System Architecture and Data Flow

The application follows a client-server architecture using Flask as the backend framework and SQLite as the database.

### Incident Reporting Workflow

1. The user submits incident details through an HTML form.
2. Flask receives the submitted information through HTTP POST requests.
3. The backend validates the submitted data.
4. Python executes an SQL INSERT statement to store the incident in SQLite.
5. When the dashboard is requested, Flask retrieves incident records using SQL queries.
6. Jinja templates render the retrieved information into HTML tables and dashboard components.
7. Chart.js visualises analytical results such as incident distribution and resolution trends.

### Technology Responsibilities

- HTML, CSS and JavaScript: User interface.
- Flask: Request handling and application logic.
- Python: Validation and data processing.
- SQLite: Persistent incident storage.
- SQL: Data retrieval and aggregation.
- Jinja: Dynamic HTML rendering.
- Chart.js: Data visualisation.

## Installation and Setup

Clone or download the project.

Create and activate a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## 8. Testing

The application has undergone functional and analytical testing using synthetic incident records.

Testing includes incident reporting, validation, filtering, assignment, status updates, resolution tracking and dashboard calculations.


### Functional Testing

| Test scenario | Expected result | Outcome |
|---|---|---|
| Submit valid incident | Incident saved successfully | Passed |
| Submit incomplete form | Submission rejected | Passed |
| Submit invalid department or priority | Invalid value rejected | Passed |
| Filter incidents | Matching records displayed | Passed |
| Assign support personnel | Assignment saved | Passed |
| Update incident status | Status updated | Passed |
| Resolve incident | Resolution timestamp saved | Passed |
| Access nonexistent incident ID | Incident not found response | Passed |

### Analytics Testing

- Verified priority counts against total incident records.
- Verified monthly incident totals against database records.
- Compared department resolution rates with direct SQL calculations.
- Verified average resolution time against SQLite calculations.

### Test Data

Synthetic incident records were used throughout development and testing. No real patient information was used.

## 9. Data Privacy

This project uses synthetic incident data for development and demonstration.

It is not intended to store real patient information or confidential clinical records.

## 10. Future Improvements

- User authentication and role-based access control.
- Advanced incident reporting and audit trails.
- Exportable incident reports.
- More advanced analytics.
- Improved dashboard visualisation.
- Deployment to a secure hosting environment.

## 11. Project Status

Version 1.0 – Initial development and testing completed.

