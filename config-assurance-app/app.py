from flask import Flask, render_template, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

def load_config_data():
    """Load configuration assurance data from JSON file"""
    json_path = 'config_assurance_results.json'
    try:
        with open(json_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {json_path} not found")
        return None
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {json_path}")
        return None

@app.route('/')
def dashboard():
    """Main dashboard view"""
    data = load_config_data()
    if not data:
        return render_template('error.html', message="Could not load configuration data")
    
    compliant_hosts = sum(1 for host in data['hosts'] if host['overall_compliant'])
    total_hosts = len(data['hosts'])
    
    stats = {
        'total_hosts': total_hosts,
        'compliant_hosts': compliant_hosts,
        'total_checks': data['total_checks'],
        'passed_checks': data['passed_checks'],
        'execution_timestamp': data['execution_timestamp']
    }
    
    return render_template('dashboard.html', 
                         hosts=data['hosts'], 
                         stats=stats)

@app.route('/host/<hostname>')
def host_detail(hostname):
    """Detailed view for a specific host"""
    data = load_config_data()
    if not data:
        return render_template('error.html', message="Could not load configuration data")
    
    host = next((h for h in data['hosts'] if h['hostname'] == hostname), None)
    if not host:
        return render_template('error.html', message=f"Host {hostname} not found")
    
    return render_template('host_detail.html', host=host)

@app.route('/debug')
def debug():
    """Debug view for testing g52 data"""
    data = load_config_data()
    if not data:
        return render_template('error.html', message="Could not load configuration data")
    return render_template('debug.html', hosts=data['hosts'])

@app.route('/api/data')
def api_data():
    """API endpoint for JSON data"""
    data = load_config_data()
    if not data:
        return jsonify({'error': 'Could not load configuration data'}), 500
    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)