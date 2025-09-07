#!/usr/bin/env python3
"""
AI Reporter for OpenZeppelin Verification Reports
A module to analyze smart contract verification reports using AI models via OpenRouter API.
"""

import argparse
import json
import os
import sys
import requests
from pathlib import Path
from typing import Dict, Any, Optional, List
import re
from dotenv import load_dotenv

class AIReporter:
    def __init__(self, api_key: str, site_url: str = "", site_name: str = ""):
        """
        Initialize AI Reporter with OpenRouter API configuration.
        
        Args:
            api_key (str): OpenRouter API key
            site_url (str): Optional site URL for rankings
            site_name (str): Optional site name for rankings
        """
        self.api_key = api_key
        self.site_url = site_url
        self.site_name = site_name
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        
    def _make_api_request(self, prompt: str, model: str = "qwen/qwen3-coder") -> Dict[str, Any]:
        """
        Make API request to OpenRouter.
        
        Args:
            prompt (str): The prompt to send to the AI model
            model (str): The model to use (default: qwen/qwen3-coder)
            
        Returns:
            Dict[str, Any]: API response
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        # Add optional headers if provided
        if self.site_url:
            headers["HTTP-Referer"] = self.site_url
        if self.site_name:
            headers["X-Title"] = self.site_name
            
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
        
        try:
            response = requests.post(self.base_url, headers=headers, json=data)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise Exception(f"API request failed: {e}")
    
    def read_report_file(self, file_path: str) -> str:
        """
        Read report file content.
        
        Args:
            file_path (str): Path to the report file
            
        Returns:
            str: File content
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            raise Exception(f"Failed to read file {file_path}: {e}")
    
    def parse_verification_report(self, content: str) -> Dict[str, Any]:
        """
        Parse OpenZeppelin verification report to extract key information.
        Supports both .txt and .md format reports.
        
        Args:
            content (str): Report file content
            
        Returns:
            Dict[str, Any]: Parsed report data
        """
        # Extract summary information for both formats
        summary_match = re.search(r'## Summary.*?##', content, re.DOTALL)
        if not summary_match:
            # Try to find summary in text format
            summary_match = re.search(r'Contract:.*?Files with differences: \d+', content)
            if not summary_match:
                # Try alternative text format pattern
                total_files_match = re.search(r'Total OpenZeppelin files analyzed: (\d+)', content)
                if total_files_match:
                    summary_match = re.search(r'.*?Files with differences: \d+', content)
        
        # Extract detailed results - handle both table and list formats
        table_match = re.search(r'\| Status \| File \| Version \| Result \|.*?(?=\n\n|\Z)', content, re.DOTALL)
        if not table_match:
            # For text format, look for the results section
            table_match = re.search(r'✓.*?\n(?:⚠️.*?\n)*', content, re.DOTALL)
        
        # Extract files with differences - works for both formats
        diff_files = re.findall(r'⚠️\s+(.*?)\s+differs from reference', content)
        if not diff_files:
            # Alternative pattern for text format
            diff_files = re.findall(r'⚠️\s+(.*)', content)
        
        # Extract files with no differences - works for both formats
        ok_files = re.findall(r'✓\s+(.*?)\s+matches reference', content)
        if not ok_files:
            # Alternative pattern for text format
            ok_files = re.findall(r'✓\s+(.*)', content)
        
        return {
            'summary': summary_match.group(0) if summary_match else "No summary found",
            'table': table_match.group(0) if table_match else "No table found",
            'differences': diff_files,
            'matches': ok_files,
            'total_files': len(diff_files) + len(ok_files),
            'different_files_count': len(diff_files),
            'matching_files_count': len(ok_files)
        }
    
    def generate_security_analysis(self, report_data: Dict[str, Any]) -> str:
        """
        Generate security analysis using AI.
        
        Args:
            report_data (Dict[str, Any]): Parsed report data
            
        Returns:
            str: AI-generated security analysis
        """
        prompt = f"""
        Analyze the following OpenZeppelin contract verification report and provide a security assessment:

        Report Summary:
        {report_data['summary']}

        Detailed Results:
        {report_data['table']}

        Files with differences: {report_data['differences']}
        Files matching reference: {report_data['matches']}

        Please provide:
        If there are no differences were detected between the deployed contract source code answer "No differences detected".
        1. Security Risk Assessment - What are the potential security implications of the differences found?
        2. Critical Issues - Which differences are most concerning from a security perspective? Are there any changes on functions?
        3. Recommendations - What actions should be taken to address these issues?
        4. Overall Risk Level - None/Low/Medium/High/Critical
        5. Summary - Brief overview of the changes

        Format your response as a structured report with clear sections.
        """
        
        response = self._make_api_request(prompt)
        return response['choices'][0]['message']['content']
    
    def generate_technical_summary(self, report_data: Dict[str, Any]) -> str:
        """
        Generate technical summary using AI.
        
        Args:
            report_data (Dict[str, Any]): Parsed report data
            
        Returns:
            str: AI-generated technical summary
        """
        prompt = f"""
        Provide a technical summary of the following OpenZeppelin contract verification report:

        Report Summary:
        {report_data['summary']}

        Detailed Results:
        {report_data['table']}

        Statistics:
        - Total files analyzed: {report_data['total_files']}
        - Files with differences: {report_data['different_files_count']}
        - Files matching reference: {report_data['matching_files_count']}

        Please provide:
        1. Executive Summary - High-level overview for technical stakeholders
        2. Key Findings - Most important technical observations
        3. Compliance Status - How well does this implementation adhere to standards?
        4. Version Analysis - Comments on version usage and consistency
        5. Recommendations - Technical improvements and best practices

        Keep the response concise and focused on technical aspects.
        """
        
        response = self._make_api_request(prompt)
        return response['choices'][0]['message']['content']
    
    def analyze_report(self, report_file: str, analysis_type: str = "security") -> str:
        """
        Analyze a verification report using AI.
        
        Args:
            report_file (str): Path to the report file
            analysis_type (str): Type of analysis ("security" or "technical")
            
        Returns:
            str: AI-generated analysis
        """
        # Read and parse report
        content = self.read_report_file(report_file)
        report_data = self.parse_verification_report(content)
        
        # Generate analysis based on type
        if analysis_type == "security":
            return self.generate_security_analysis(report_data)
        elif analysis_type == "technical":
            return self.generate_technical_summary(report_data)
        else:
            raise ValueError("Invalid analysis type. Use 'security' or 'technical'")
    
    def compare_reports(self, report_files: List[str]) -> str:
        """
        Compare multiple reports and generate comparative analysis.
        
        Args:
            report_files (List[str]): List of report file paths
            
        Returns:
            str: AI-generated comparative analysis
        """
        reports_data = []
        for file_path in report_files:
            content = self.read_report_file(file_path)
            report_data = self.parse_verification_report(content)
            report_data['file_name'] = os.path.basename(file_path)
            reports_data.append(report_data)
        
        # Create comparison prompt
        comparison_data = []
        for report in reports_data:
            comparison_data.append(f"""
            Report: {report['file_name']}
            Files analyzed: {report['total_files']}
            Files with differences: {report['different_files_count']}
            Files matching: {report['matching_files_count']}
            """)
        
        prompt = f"""
        Compare the following OpenZeppelin verification reports and provide a comparative analysis:

        {chr(10).join(comparison_data)}

        Please provide:
        1. Comparison Summary - Overall differences between reports
        2. Trend Analysis - Are differences increasing or decreasing?
        3. Risk Comparison - Which report shows higher security risk?
        4. Best Practices - Which implementation follows standards better?
        5. Recommendations - Actions to improve consistency across implementations

        Format your response as a structured comparative report.
        """
        
        response = self._make_api_request(prompt)
        return response['choices'][0]['message']['content']

def main():
    """
    Main entry point for the AI Reporter.
    """
    parser = argparse.ArgumentParser(
        description="AI Reporter for OpenZeppelin Verification Reports",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  ai_reporter.py --report report.md --type security --apikey YOUR_API_KEY
  ai_reporter.py --report report.txt --type technical --apikey YOUR_API_KEY
  ai_reporter.py --compare report1.md report2.md --apikey YOUR_API_KEY
        """
    )
    
    parser.add_argument(
        '--report', '-r',
        type=str,
        help='Path to the verification report file'
    )
    
    parser.add_argument(
        '--compare', '-c',
        type=str,
        nargs='+',
        help='Compare multiple report files'
    )
    
    parser.add_argument(
        '--type', '-t',
        type=str,
        choices=['security', 'technical'],
        default='security',
        help='Type of analysis (security or technical)'
    )
    
    parser.add_argument(
        '--apikey', '-k',
        type=str,
        help='OpenRouter API key (optional if set in OPENROUTER_API_KEY environment variable)'
    )
    
    parser.add_argument(
        '--site-url',
        type=str,
        help='Optional site URL for rankings'
    )
    
    parser.add_argument(
        '--site-name',
        type=str,
        help='Optional site name for rankings'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        help='Output file for the analysis (optional)'
    )
    
    # Load environment variables
    load_dotenv()
    
    args = parser.parse_args()
    
    try:
        # Get API key from argument or environment variable
        api_key = args.apikey or os.getenv('OPENROUTER_API_KEY')
        if not api_key:
            raise Exception("OpenRouter API key not found. Please provide --apikey argument or set OPENROUTER_API_KEY in .env file")
        
        # Initialize AI Reporter
        reporter = AIReporter(
            api_key=api_key,
            site_url=args.site_url or "",
            site_name=args.site_name or ""
        )
        
        # Perform analysis
        if args.compare:
            # Compare multiple reports
            analysis = reporter.compare_reports(args.compare)
        elif args.report:
            # Analyze single report
            analysis = reporter.analyze_report(args.report, args.type)
        else:
            raise Exception("Either --report or --compare must be specified")
        
        # Output results
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(analysis)
            print(f"Analysis written to {args.output}")
        else:
            print(analysis)
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
