# ResolveAI – AI-Powered IT Helpdesk & Ticket Automation System

ResolveAI is a web-based IT helpdesk ticketing system that integrates machine learning and automation to streamline IT support operations.

The system automatically classifies support tickets, predicts their priority, assigns them to the appropriate support team, and recommends similar resolved tickets to help support agents manage issues more efficiently.

## Project Overview

Traditional IT helpdesk systems often rely on manual ticket categorisation, prioritisation, and assignment. ResolveAI addresses these challenges by integrating AI-powered classification and automated ticket management into a centralised web-based platform.

## Key Features

### 1. User Authentication & Role-Based Access Control
- User registration and login.
- Separate User and Agent roles.
- Role-based dashboard access.
- Password hashing and authentication.

### 2. AI-Powered Ticket Classification
- Automatically classifies support tickets into:
  - Network
  - Hardware
  - Software
  - Account
- Uses TF-IDF vectorisation and Logistic Regression.

### 3. Automated Priority Prediction
- Predicts ticket priority using predefined keyword-based rules.
- Supports three priority levels:
  - High
  - Medium
  - Low

### 4. Automatic Team Assignment
Automatically assigns tickets to the appropriate support team based on the predicted category.

| Category | Assigned Team |
|---|---|
| Network | Network Support |
| Hardware | Hardware Support |
| Software | Software Support |
| Account | Account Support |

### 5. Similar Ticket Recommendation
- Uses TF-IDF vectorisation.
- Calculates textual similarity using Cosine Similarity.
- Recommends up to three similar resolved tickets.

### 6. Dashboard & Ticket Management
- User dashboard with ticket statistics.
- Agent dashboard with team ticket statistics.
- Ticket submission and tracking.
- Ticket status management.
- Category and priority visualisations.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| Backend | Python, Flask |
| Database | MySQL |
| ORM | Flask-SQLAlchemy |
| Authentication | Flask-Login |
| Machine Learning | Scikit-learn |
| Text Processing | TF-IDF |
| Classification Algorithm | Logistic Regression |
| Similarity Algorithm | Cosine Similarity |
| Data Visualisation | Chart.js |
| Testing | Pytest, Playwright |

## System Architecture

```text
                   User / Agent
                        |
                        v
               Frontend Interface
             (HTML, CSS, Bootstrap)
                        |
                        v
                  Flask Backend
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
    Authentication  Ticket Input   Dashboard
    (Flask-Login)   Validation     & Analytics
                        |
                        v
                 AI Processing
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
      Category      Priority      Team
   Classification  Prediction   Assignment
   (TF-IDF +       (Rule-Based) (Category-Based)
   Logistic Reg.)
          |
          v
   Similar Ticket Recommendation
    (TF-IDF + Cosine Similarity)
          |
          v
                 MySQL Database
```

## Screenshots

Screenshots of the system interface will be added here.

Suggested screenshots:

| Screenshot | Description |
|---|---|
| Login Page | User authentication interface |
| User Dashboard | User ticket statistics |
| Agent Dashboard | Agent team ticket overview |
| Submit Ticket | Ticket submission form |
| AI Recommendations | Similar resolved ticket recommendations |
| Ticket Details | Ticket information and status management |

## Project Structure

```text
ResolveAI/
│
├── app/
│   ├── routes/
│   │   ├── auth.py
│   │   ├── dashboard.py
│   │   └── tickets.py
│   ├── templates/
│   ├── static/
│   │   └── css/
│   ├── __init__.py
│   └── models.py
│
├── ml/
│   ├── train_data.csv
│   ├── train_model.py
│   ├── classifier.py
│   └── ticket_classifier.pkl
│
├── tests/
│   ├── conftest.py
│   ├── test_routes.py
│   ├── test_tickets.py
│   ├── test_classifier.py
│   ├── test_priority.py
│   └── test_similar_recommendation.py
│
├── docs/
│   └── QA_TEST_REPORT.md
│
├── config.py
├── run.py
├── init_db.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd ResolveAI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL Database

Create the database using MySQL Workbench:

```sql
CREATE DATABASE resolveai_db;
```

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the database connection using your own MySQL credentials.

Do not upload `.env` to GitHub.

### 6. Initialise the Database

```bash
python init_db.py
```

### 7. Run the Application

```bash
python run.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## Testing Results

The project underwent functional and security testing.

| Testing Category | Result |
|---|---|
| Authentication Testing | Passed |
| User Ticket Management | Passed |
| AI Functionality Testing | Passed |
| Agent Functionality Testing | Passed |
| Dashboard Testing | Passed |
| Role-Based Access Control | Passed |
| Unauthorized Ticket Access | Passed |
| Invalid Status Update | Not Manually Tested |

For detailed testing information, refer to [`docs/QA_TEST_REPORT.md`](docs/QA_TEST_REPORT.md).

## Future Improvements

- Expand the ticket classification training dataset.
- Improve model generalisation and prediction accuracy.
- Perform additional security testing.
- Enhance ticket analytics and reporting capabilities.

## Author

Developed as a personal portfolio project to demonstrate skills in web development, machine learning integration, database management, and software testing.

## Screenshots

### Login Page
![Login Page](screenshots/login.webp)

### User Dashboard
![User Dashboard](screenshots/user-dashboard.webp)

### Agent Dashboard
![Agent Dashboard](screenshots/agent-dashboard.webp)

### Submit Ticket
![Submit Ticket](screenshots/submit-ticket.webp)

### AI Recommendations
![AI Recommendations](screenshots/ai-recommendations.webp)

### Ticket Details
![Ticket Details](screenshots/ticket-details.webp)