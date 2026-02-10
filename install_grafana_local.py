#!/usr/bin/env python3
"""
Manual Grafana Setup without Docker
This script downloads and sets up Grafana locally
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
import json
from pathlib import Path

def download_grafana():
    """Download Grafana for Windows"""
    print("Downloading Grafana for Windows...")
    
    # Grafana download URL for Windows
    grafana_url = "https://dl.grafana.com/oss/release/grafana-10.2.0.windows-amd64.zip"
    zip_path = "grafana.zip"
    
    try:
        urllib.request.urlretrieve(grafana_url, zip_path)
        print(f"Downloaded {zip_path}")
        return zip_path
    except Exception as e:
        print(f"Error downloading Grafana: {e}")
        return None

def extract_grafana(zip_path):
    """Extract Grafana from zip file"""
    print("Extracting Grafana...")
    
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(".")
        print("Grafana extracted successfully")
        
        # Find extracted directory
        for item in os.listdir("."):
            if item.startswith("grafana-") and os.path.isdir(item):
                return item
        
        return None
    except Exception as e:
        print(f"Error extracting Grafana: {e}")
        return None

def setup_grafana_config(grafana_dir):
    """Setup Grafana configuration"""
    print("Setting up Grafana configuration...")
    
    config_dir = os.path.join(grafana_dir, "conf")
    if not os.path.exists(config_dir):
        os.makedirs(config_dir)
    
    # Create custom.ini
    config_content = """
[server]
http_port = 3000
host = 127.0.0.1

[database]
path = grafana.db

[security]
admin_user = admin
admin_password = admin123

[users]
allow_sign_up = false
"""
    
    config_file = os.path.join(config_dir, "custom.ini")
    with open(config_file, 'w') as f:
        f.write(config_content)
    
    print(f"Configuration saved to {config_file}")

def create_datasource_config(grafana_dir):
    """Create Prometheus datasource configuration"""
    print("Creating datasource configuration...")
    
    provisioning_dir = os.path.join(grafana_dir, "data", "provisioning")
    datasources_dir = os.path.join(provisioning_dir, "datasources")
    
    os.makedirs(datasources_dir, exist_ok=True)
    
    datasource_config = {
        "apiVersion": 1,
        "datasources": [
            {
                "name": "Prometheus",
                "type": "prometheus",
                "access": "proxy",
                "url": "http://localhost:8000",
                "isDefault": True,
                "editable": True
            }
        ]
    }
    
    datasource_file = os.path.join(datasources_dir, "prometheus.yml")
    with open(datasource_file, 'w') as f:
        json.dump(datasource_config, f, indent=2)
    
    print(f"Datasource configuration saved to {datasource_file}")

def start_grafana(grafana_dir):
    """Start Grafana server"""
    print("Starting Grafana...")
    
    bin_dir = os.path.join(grafana_dir, "bin")
    grafana_server = os.path.join(bin_dir, "grafana-server.exe")
    
    if not os.path.exists(grafana_server):
        print(f"Grafana server not found at {grafana_server}")
        return False
    
    try:
        # Start Grafana in background
        subprocess.Popen([grafana_server, "-config", os.path.join(grafana_dir, "conf", "custom.ini")])
        print("Grafana starting...")
        print("Please wait 30 seconds for Grafana to fully start")
        print("Then visit: http://localhost:3000 (admin/admin123)")
        return True
    except Exception as e:
        print(f"Error starting Grafana: {e}")
        return False

def main():
    """Main installation process"""
    print("=== Grafana Local Setup (No Docker) ===")
    print()
    
    # Check if Grafana already exists
    for item in os.listdir("."):
        if item.startswith("grafana-") and os.path.isdir(item):
            print(f"Grafana directory found: {item}")
            choice = input("Use existing Grafana installation? (y/n): ").lower()
            if choice == 'y':
                setup_grafana_config(item)
                create_datasource_config(item)
                start_grafana(item)
                return
    
    # Download and install Grafana
    zip_path = download_grafana()
    if not zip_path:
        print("Failed to download Grafana")
        return
    
    grafana_dir = extract_grafana(zip_path)
    if not grafana_dir:
        print("Failed to extract Grafana")
        return
    
    # Setup configuration
    setup_grafana_config(grafana_dir)
    create_datasource_config(grafana_dir)
    
    # Start Grafana
    if start_grafana(grafana_dir):
        print("\n=== Setup Complete ===")
        print("Grafana URL: http://localhost:3000")
        print("Username: admin")
        print("Password: admin123")
        print("\nMake sure your metrics server is running on port 8000")
        print("Then add a Prometheus datasource pointing to http://localhost:8000")
    
    # Cleanup
    try:
        os.remove(zip_path)
        print("Cleaned up download files")
    except:
        pass

if __name__ == "__main__":
    main()
