# Dashboard Demo Deployment

This repository contains a containerized dashboard demo application packaged as `config-assurance-app-updated.tar.xz`.

## What's Included

- **Fake Demo Data**: All hostnames and domains have been sanitized for demo purposes
- **Dynamic Host Counting**: The dashboard automatically calculates host totals from the data
- **Sample Hosts**: 
  - `srv-web-01.demotech.local` (non-compliant)
  - `srv-db-02.acmecorp.internal` (non-compliant)
- **Ready to Run**: Container includes all dependencies and demo configuration

## Storage Options

### Option 1: Git Repository (Recommended)
```bash
# Add the tar file to git (if not already tracked)
git add config-assurance-app-updated.tar.xz
git commit -m "Add dashboard demo container"
git push origin main
```

### Option 2: Container Registry
```bash
# Load the container image
xz -dc config-assurance-app-updated.tar.xz | docker load

# Tag for your registry
docker tag config-assurance-app-updated:latest your-registry.com/config-assurance-app:latest

# Push to registry
docker push your-registry.com/config-assurance-app:latest
```

### Option 3: File Storage
- Upload `config-assurance-app-updated.tar.xz` to your preferred file storage (AWS S3, Google Drive, etc.)
- Keep this README with download instructions

## Deployment Instructions

### Prerequisites
- Docker installed on target system
  - **Windows users**: Ensure Docker Desktop is running before proceeding
  - **WSL users**: Docker Desktop must be running on Windows host
- Sufficient disk space (~500MB for container)

### Quick Start

1. **Download/Transfer the container file**
   ```bash
   # If from git repository
   git clone <your-repo-url>
   cd dashboard-demo
   
   # If from file storage, download config-assurance-app-updated.tar.xz
   ```

2. **Load the Docker image**
   ```bash
   xz -dc config-assurance-app-updated.tar.xz | docker load
   ```

3. **Run the container**
   ```bash
   # Basic run
   docker run -p 5000:5000 config-assurance-app-updated:latest
   
   # Run in background with restart policy (recommended)
   docker run -d --name dashboard-demo --restart unless-stopped -p 5000:5000 config-assurance-app-updated:latest
   ```

4. **Access the dashboard**
   - Open browser to: http://localhost:5000
   - The dashboard should be accessible immediately

## Customizing Demo Data

To modify the demo data (add/remove hosts, change compliance status):

1. **Extract current config** (optional):
   ```bash
   docker cp dashboard-demo:/app/config_assurance_results.json ./
   ```

2. **Edit the JSON file** to add/remove hosts or modify check results

3. **Update the running container**:
   ```bash
   docker cp config_assurance_results.json dashboard-demo:/app/
   ```

4. **Refresh browser** - changes appear immediately (Flask auto-reloads)

**Note**: The dashboard automatically calculates total host counts, so you only need to modify the `hosts` array.

### Advanced Deployment

#### Using Docker Compose (if available)
```bash
# If docker-compose.yml exists in the container
docker run --rm -v $(pwd):/output config-assurance-app-updated:latest cp docker-compose.yml /output/
docker-compose up -d
```

#### Custom Port
```bash
docker run -p 8080:5000 config-assurance-app-updated:latest
# Access at: http://localhost:8080
```

#### With Volume Mounting (for data persistence)
```bash
docker run -p 5000:5000 -v $(pwd)/data:/app/data config-assurance-app-updated:latest
```

### Troubleshooting

#### Container won't start
```bash
# Check if image loaded correctly
docker images | grep config-assurance-app-updated

# Check container logs
docker logs dashboard-demo
```

#### Port already in use
```bash
# Use different port
docker run -p 5001:5000 config-assurance-app-updated:latest

# Or stop conflicting service
sudo lsof -i :5000
```

#### Permission issues
```bash
# Run with user privileges
docker run --user $(id -u):$(id -g) -p 5000:5000 config-assurance-app-updated:latest
```

### Stopping the Container
```bash
# Stop running container
docker stop dashboard-demo

# Remove container
docker rm dashboard-demo

# Remove image (if needed)
docker rmi config-assurance-app-updated:latest
```

## Container Details
- **Image Name**: config-assurance-app-updated:latest
- **Exposed Port**: 5000
- **Base**: Python Flask application
- **Size**: ~400MB compressed