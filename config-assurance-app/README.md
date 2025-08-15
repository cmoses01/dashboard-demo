# Config Assurance Dashboard

A containerized Flask application for visualizing infrastructure configuration compliance data.

## Features

- 📊 **Interactive Dashboard** - Overview of total host compliance with impressive visual metrics
- 🖥️ **Host Details** - Detailed view of each host's configuration checks
- 🎨 **Modern Design** - Clean, responsive UI with gradient backgrounds and animations  
- 🐳 **Containerized** - Easy deployment with Docker
- 📱 **Responsive** - Works on desktop, tablet, and mobile devices

## Quick Start

1. **Build and run with Docker Compose:**
   ```bash
   cd config-assurance-app
   docker-compose up --build
   ```

2. **Or run locally:**
   ```bash
   cd config-assurance-app
   pip install -r requirements.txt
   python app.py
   ```

3. **Access the dashboard:**
   - Open http://localhost:5000 in your browser

## Data Source

The app automatically loads data from `config_assurance_results.json` in the parent directory. The JSON file should contain:

- Host compliance status
- Individual check results  
- Pass/fail statistics
- Execution timestamps

## Dashboard Features

### Main Dashboard
- **Total Host Compliance** - High-level overview at the top
- **Host Cards** - Each host displayed with compliance status
- **Statistics Grid** - Visual metrics for passed/failed checks
- **Navigation** - Click any host to view detailed results

### Host Detail View
- **Comprehensive Check Results** - All configuration checks for the selected host
- **Expected vs Actual** - Side-by-side comparison of configurations
- **Visual Status** - Color-coded pass/fail indicators
- **Back Navigation** - Return to main dashboard

## Technology Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML5, CSS3, JavaScript
- **Styling:** Custom CSS with CSS Grid and Flexbox
- **Icons:** Font Awesome
- **Containerization:** Docker