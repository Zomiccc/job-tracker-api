const API_BASE_URL = 'http://localhost:5000';

// DOM Elements
const applicationForm = document.getElementById('applicationForm');
const applicationsList = document.getElementById('applicationsList');
const applicationCount = document.getElementById('applicationCount');
const loadingSpinner = document.getElementById('loadingSpinner');
const toast = document.getElementById('toast');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadApplications();
    
    // Set today's date as default
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('applied_date').value = today;
});

// Form submission
applicationForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        company: document.getElementById('company').value.trim(),
        role: document.getElementById('role').value.trim(),
        platform: document.getElementById('platform').value,
        status: document.getElementById('status').value,
        applied_date: document.getElementById('applied_date').value || new Date().toISOString().split('T')[0]
    };
    
    try {
        showLoading();
        const response = await fetch(`${API_BASE_URL}/applications`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showToast('Application added successfully!', 'success');
            applicationForm.reset();
            document.getElementById('applied_date').value = new Date().toISOString().split('T')[0];
            loadApplications();
        } else {
            showToast(data.error || 'Error adding application', 'error');
        }
    } catch (error) {
        showToast('Failed to connect to server. Make sure the Flask app is running.', 'error');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
});

// Load all applications
async function loadApplications() {
    try {
        showLoading();
        const response = await fetch(`${API_BASE_URL}/applications`);
        const applications = await response.json();
        
        if (response.ok) {
            displayApplications(applications);
            applicationCount.textContent = applications.length;
        } else {
            showToast('Error loading applications', 'error');
        }
    } catch (error) {
        showToast('Failed to connect to server. Make sure the Flask app is running.', 'error');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
}

// Display applications
function displayApplications(applications) {
    if (applications.length === 0) {
        applicationsList.innerHTML = `
            <div class="empty-state">
                <p>No applications yet. Add your first job application above!</p>
            </div>
        `;
        return;
    }
    
    applicationsList.innerHTML = applications.map(app => `
        <div class="application-card" data-id="${app.id}">
            <div class="application-info">
                <h3>${escapeHtml(app.company)}</h3>
                <p><strong>Role:</strong> ${escapeHtml(app.role)}</p>
                <div class="application-meta">
                    <span class="meta-item">📱 ${escapeHtml(app.platform)}</span>
                    <span class="meta-item">📅 ${formatDate(app.applied_date)}</span>
                </div>
            </div>
            <div class="application-actions">
                <select class="status-selector status-badge status-${app.status}" 
                        onchange="updateStatus(${app.id}, this.value)" 
                        data-status="${app.status}">
                    <option value="applied" ${app.status === 'applied' ? 'selected' : ''}>Applied</option>
                    <option value="interview" ${app.status === 'interview' ? 'selected' : ''}>Interview</option>
                    <option value="rejected" ${app.status === 'rejected' ? 'selected' : ''}>Rejected</option>
                </select>
                <button class="btn-small btn-delete" onclick="deleteApplication(${app.id})">Delete</button>
            </div>
        </div>
    `).join('');
}

// Update application status
async function updateStatus(id, newStatus) {
    try {
        showLoading();
        const response = await fetch(`${API_BASE_URL}/applications/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ status: newStatus })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showToast('Status updated successfully!', 'success');
            loadApplications();
        } else {
            showToast(data.error || 'Error updating status', 'error');
            loadApplications(); // Reload to revert UI
        }
    } catch (error) {
        showToast('Failed to update status', 'error');
        console.error('Error:', error);
        loadApplications(); // Reload to revert UI
    } finally {
        hideLoading();
    }
}

// Delete application
async function deleteApplication(id) {
    if (!confirm('Are you sure you want to delete this application?')) {
        return;
    }
    
    try {
        showLoading();
        const response = await fetch(`${API_BASE_URL}/applications/${id}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showToast('Application deleted successfully!', 'success');
            loadApplications();
        } else {
            showToast(data.error || 'Error deleting application', 'error');
        }
    } catch (error) {
        showToast('Failed to delete application', 'error');
        console.error('Error:', error);
    } finally {
        hideLoading();
    }
}

// Utility functions
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric' 
    });
}

function showLoading() {
    loadingSpinner.classList.remove('hidden');
}

function hideLoading() {
    loadingSpinner.classList.add('hidden');
}

function showToast(message, type = 'success') {
    toast.textContent = message;
    toast.className = `toast ${type}`;
    toast.classList.remove('hidden');
    
    setTimeout(() => {
        toast.classList.add('hidden');
    }, 3000);
}

