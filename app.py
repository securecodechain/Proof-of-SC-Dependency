#!/usr/bin/env python3
"""
Flask Web Application for Smart Contract Dependency Analysis
"""

import os
import sys
import json
import subprocess
import threading
from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Configuration
OUTPUT_DIR = './sourcecodes'
REPORTS_DIR = './reports'
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

def load_chains():
    """Load chains from chains.json file"""
    try:
        with open('chains.json', 'r') as f:
            chain_data = json.load(f)
        return chain_data
    except Exception as e:
        logger.error(f"Error loading chains: {e}")
        return {}

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/chains')
def get_chains():
    """Get list of available chains"""
    chains = load_chains()
    return jsonify(chains)

@app.route('/api/analyze', methods=['POST'])
def analyze_contract():
    """Analyze a smart contract"""
    try:
        data = request.get_json()
        address = data.get('address')
        chain = data.get('chain')
        
        if not address or not chain:
            return jsonify({'error': 'Address and chain are required'}), 400
        
        # Get contract name (use first 10 chars of address as fallback)
        contract_name = f"Contract_{address[:10]}"
        
        # Run contract downloader
        logger.info(f"Downloading contract {address} from {chain}")
        
        # Create reports directory for this contract
        contract_reports_dir = os.path.join(REPORTS_DIR, f"{contract_name}_{address}")
        os.makedirs(contract_reports_dir, exist_ok=True)
        
        # Run contract downloader
        downloader_cmd = [
            sys.executable, 'contract_downloader.py',
            '--address', address,
            '--chainid', chain,
            '--output', OUTPUT_DIR,
            '--verify-oz',
            '--oz-report', os.path.join(contract_reports_dir, 'verification_report.txt')
        ]
        
        result = subprocess.run(
            downloader_cmd,
            capture_output=True,
            text=True,
            cwd='.'
        )
        
        if result.returncode != 0:
            logger.error(f"Downloader failed: {result.stderr}")
            return jsonify({'error': f'Downloader failed: {result.stderr}'}), 500
        
        # Run AI reporter if verification report exists
        verification_report = os.path.join(contract_reports_dir, 'verification_report.txt')
        ai_report = os.path.join(contract_reports_dir, 'ai_analysis.txt')
        
        if os.path.exists(verification_report):
            ai_cmd = [
                sys.executable, 'ai_reporter.py',
                '--report', verification_report,
                '--type', 'security',
                '--output', ai_report
            ]
            
            ai_result = subprocess.run(
                ai_cmd,
                capture_output=True,
                text=True,
                cwd='.'
            )
            
            if ai_result.returncode != 0:
                logger.warning(f"AI reporter failed: {ai_result.stderr}")
        
        # Read reports
        non_ai_report_content = ""
        ai_report_content = ""
        
        if os.path.exists(verification_report):
            with open(verification_report, 'r') as f:
                non_ai_report_content = f.read()
        
        if os.path.exists(ai_report):
            with open(ai_report, 'r') as f:
                ai_report_content = f.read()
        
        return jsonify({
            'success': True,
            'non_ai_report': non_ai_report_content,
            'ai_report': ai_report_content
        })
        
    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/api/sample-reports')
def get_sample_reports():
    """Get sample reports for demo"""
    try:
        sample_reports = {}
        
        # Check for existing sample reports
        sample_files = [
            'citrea_usdc_report.txt',
            'analysis.txt',
            'upgradeable_test_report.txt'
        ]
        
        for filename in sample_files:
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    sample_reports[filename] = f.read()
        
        return jsonify(sample_reports)
    except Exception as e:
        logger.error(f"Error loading sample reports: {e}")
        return jsonify({'error': 'Failed to load sample reports'}), 500

@app.route('/reports/<path:filename>')
def serve_report(filename):
    """Serve report files"""
    return send_from_directory(REPORTS_DIR, filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
