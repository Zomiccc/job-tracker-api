# Job Tracker API (MVP)

A minimal REST API to track job applications with CRUD functionality using Python, Flask, and SQLite.

## MVP Goal

Allow a user to add, view, update, and delete job applications using simple API calls.

## What Problem Does It Solve?

- **Store all applications in one place** - Never forget where you applied
- **Track status easily** - Update from "applied" → "interview" → "rejected"
- **Extensible** - Can be extended later with frontend, auth, etc.

## MVP Scope

### ✅ INCLUDED (must-have)
- Add a job application
- List all applications
- Update application status
- Delete an application

### ❌ EXCLUDED (not MVP)
- User accounts
- Authentication
- UI / frontend
- Notifications
- Analytics
- Cloud deployment

## Data Model

Single table: `applications`

| Field | Type | Description |
|-------|------|-------------|
| id | INTEGER | Primary key, auto-increment |
| company | TEXT | Where you applied |
| role | TEXT | Position name |
| platform | TEXT | LinkedIn / Wellfound / etc. |
| status | TEXT | applied / interview / rejected |
| applied_date | TEXT | Date applied (YYYY-MM-DD) |

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/applications` | Add new job |
| GET | `/applications` | List all jobs |
| PUT | `/applications/{id}` | Update status |
| DELETE | `/applications/{id}` | Remove job |

## Setup

1. **Install dependencies:**
   ```bash
   # On Windows (if pip is not recognized):
   python -m pip install -r requirements.txt
   
   # On Linux/Mac:
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

   The application will be available at `http://localhost:5000`

   - **Web UI**: Visit `http://localhost:5000` in your browser
   - **API Endpoints**: Available at `http://localhost:5000/applications`
   - **API Info**: Visit `http://localhost:5000/api` for endpoint documentation

   The database (`job_tracker.db`) will be created automatically on first run.

## Web Interface

The application includes a modern web interface where you can:
- ✅ Add new job applications with a form
- ✅ View all applications in a card layout
- ✅ Update application status with a dropdown
- ✅ Delete applications with a single click
- ✅ See real-time updates and notifications

Just start the Flask server and open `http://localhost:5000` in your browser!

## API Request Examples

### 1. Add a New Job Application

**POST** `/applications`

```bash
curl -X POST http://localhost:5000/applications \
  -H "Content-Type: application/json" \
  -d '{
    "company": "Google",
    "role": "Software Engineer",
    "platform": "LinkedIn",
    "status": "applied",
    "applied_date": "2024-01-15"
  }'
```

**Response (201 Created):**
```json
{
  "id": 1,
  "company": "Google",
  "role": "Software Engineer",
  "platform": "LinkedIn",
  "status": "applied",
  "applied_date": "2024-01-15"
}
```

**Note:** `applied_date` is optional. If not provided, current date will be used.

### 2. List All Applications

**GET** `/applications`

```bash
curl http://localhost:5000/applications
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "company": "Google",
    "role": "Software Engineer",
    "platform": "LinkedIn",
    "status": "applied",
    "applied_date": "2024-01-15"
  },
  {
    "id": 2,
    "company": "Microsoft",
    "role": "Backend Developer",
    "platform": "Wellfound",
    "status": "interview",
    "applied_date": "2024-01-10"
  }
]
```

### 3. Update Application Status

**PUT** `/applications/{id}`

```bash
curl -X PUT http://localhost:5000/applications/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "interview"
  }'
```

**Response (200 OK):**
```json
{
  "id": 1,
  "company": "Google",
  "role": "Software Engineer",
  "platform": "LinkedIn",
  "status": "interview",
  "applied_date": "2024-01-15"
}
```

**Valid status values:** `applied`, `interview`, `rejected`

### 4. Delete an Application

**DELETE** `/applications/{id}`

```bash
curl -X DELETE http://localhost:5000/applications/1
```

**Response (200 OK):**
```json
{
  "message": "Application deleted successfully"
}
```

## Example Flow (Real Usage)

1. **Apply to a job** → Send POST request → save it
2. **Get interview** → Send PUT request → update status to "interview"
3. **Rejected?** → Update status to "rejected" or delete the application

## Error Responses

### Missing Required Field (400 Bad Request)
```json
{
  "error": "Missing required field: company"
}
```

### Invalid Status (400 Bad Request)
```json
{
  "error": "Invalid status. Must be one of: applied, interview, rejected"
}
```

### Application Not Found (404 Not Found)
```json
{
  "error": "Application not found"
}
```

## Project Structure

```
Job tracker/
├── app.py                  # Flask application with all endpoints
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── job_tracker.db         # SQLite database (created automatically)
├── templates/
│   └── index.html         # Main HTML frontend
└── static/
    ├── style.css          # CSS styling
    └── script.js          # JavaScript for API interactions
```

## One-Line Summary (for CV/interviews)

Built a minimal REST API to track job applications with CRUD functionality using Python, Flask, and SQLite.

## Why This is a Good MVP

- ✅ Focused on core functionality
- ✅ Avoided overengineering
- ✅ Designed to be extensible
- ✅ Simple, useful, real

---

**Remember:** If you feel tempted to add more features → That's v2, not MVP. Ship MVP. Then sleep. 😴

