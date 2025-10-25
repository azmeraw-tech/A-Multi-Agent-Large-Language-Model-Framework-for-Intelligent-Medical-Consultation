const API_URL = 'http://localhost:8000';

async function getConsultation() {
    const query = document.getElementById('consultQuery').value;
    if (!query) return alert('Please enter a query.');
    try {
        const res = await fetch(`${API_URL}/consultation`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query })
        });
        const data = await res.json();
        document.getElementById('consultResponse').innerText = data.response || 'No response';
    } catch (err) {
        document.getElementById('consultResponse').innerText = 'Error: ' + err.message;
    }
}

async function getRecommendation() {
    const symptoms = document.getElementById('symptoms').value;
    const location = document.getElementById('location').value;
    if (!symptoms) return alert('Please enter symptoms.');
    try {
        const res = await fetch(`${API_URL}/recommendation`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ symptoms, location })
        });
        const data = await res.json();
        document.getElementById('recommendResponse').innerText = data.recommendations || 'No recommendations';
    } catch (err) {
        document.getElementById('recommendResponse').innerText = 'Error: ' + err.message;
    }
}