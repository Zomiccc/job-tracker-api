from flask import Flask, request, jsonify, render_template
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

# Database file path
DATABASE = os.path.join(os.path.dirname(__file__), 'job_tracker.db')

def get_db_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with the applications table."""
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            platform TEXT NOT NULL,
            status TEXT NOT NULL,
            applied_date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET'])
def index():
    """Serve the HTML frontend."""
    return render_template('index.html')

@app.route('/api', methods=['GET'])
def api_info():
    """API info endpoint - shows available API endpoints."""
    return jsonify({
        'message': 'Job Tracker API (MVP)',
        'endpoints': {
            'POST /applications': 'Add a new job application',
            'GET /applications': 'List all job applications',
            'PUT /applications/{id}': 'Update application status',
            'DELETE /applications/{id}': 'Delete an application'
        }
    }), 200

@app.route('/applications', methods=['POST'])
def add_application():
    """Add a new job application."""
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['company', 'role', 'platform', 'status']
    for field in required_fields:
        if field not in data or not data[field]:
            return jsonify({'error': f'Missing required field: {field}'}), 400
    
    # Validate status
    valid_statuses = ['applied', 'interview', 'rejected']
    if data['status'] not in valid_statuses:
        return jsonify({'error': f'Invalid status. Must be one of: {", ".join(valid_statuses)}'}), 400
    
    # Use provided date or current date
    applied_date = data.get('applied_date', datetime.now().strftime('%Y-%m-%d'))
    
    try:
        conn = get_db_connection()
        cursor = conn.execute('''
            INSERT INTO applications (company, role, platform, status, applied_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (data['company'], data['role'], data['platform'], data['status'], applied_date))
        conn.commit()
        application_id = cursor.lastrowid
        conn.close()
        
        return jsonify({
            'id': application_id,
            'company': data['company'],
            'role': data['role'],
            'platform': data['platform'],
            'status': data['status'],
            'applied_date': applied_date
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/applications', methods=['GET'])
def list_applications():
    """List all job applications."""
    try:
        conn = get_db_connection()
        applications = conn.execute('''
            SELECT id, company, role, platform, status, applied_date
            FROM applications
            ORDER BY applied_date DESC
        ''').fetchall()
        conn.close()
        
        result = []
        for app in applications:
            result.append({
                'id': app['id'],
                'company': app['company'],
                'role': app['role'],
                'platform': app['platform'],
                'status': app['status'],
                'applied_date': app['applied_date']
            })
        
        return jsonify(result), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/applications/<int:application_id>', methods=['PUT'])
def update_application(application_id):
    """Update application status."""
    data = request.get_json()
    
    if 'status' not in data:
        return jsonify({'error': 'Missing required field: status'}), 400
    
    # Validate status
    valid_statuses = ['applied', 'interview', 'rejected']
    if data['status'] not in valid_statuses:
        return jsonify({'error': f'Invalid status. Must be one of: {", ".join(valid_statuses)}'}), 400
    
    try:
        conn = get_db_connection()
        cursor = conn.execute('''
            UPDATE applications
            SET status = ?
            WHERE id = ?
        ''', (data['status'], application_id))
        conn.commit()
        
        if cursor.rowcount == 0:
            conn.close()
            return jsonify({'error': 'Application not found'}), 404
        
        # Fetch updated application
        updated_app = conn.execute('''
            SELECT id, company, role, platform, status, applied_date
            FROM applications
            WHERE id = ?
        ''', (application_id,)).fetchone()
        conn.close()
        
        return jsonify({
            'id': updated_app['id'],
            'company': updated_app['company'],
            'role': updated_app['role'],
            'platform': updated_app['platform'],
            'status': updated_app['status'],
            'applied_date': updated_app['applied_date']
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/applications/<int:application_id>', methods=['DELETE'])
def delete_application(application_id):
    """Delete a job application."""
    try:
        conn = get_db_connection()
        cursor = conn.execute('DELETE FROM applications WHERE id = ?', (application_id,))
        conn.commit()
        conn.close()
        
        if cursor.rowcount == 0:
            return jsonify({'error': 'Application not found'}), 404
        
        return jsonify({'message': 'Application deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Initialize database on startup
    init_db()
    app.run(debug=True, port=5000)

