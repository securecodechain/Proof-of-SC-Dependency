#!/usr/bin/env python3
"""
OpenZeppelin Contract Verifier
A module to verify OpenZeppelin contracts against reference implementations.
"""

import os
import re
import requests
import difflib
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import argparse

def find_solidity_files(root_path: str) -> List[str]:
    """
    Find all Solidity files in the given root path.
    
    Args:
        root_path (str): Root directory to search for Solidity files
        
    Returns:
        List[str]: List of Solidity file paths
    """
    solidity_files = []
    for root, dirs, files in os.walk(root_path):
        for file in files:
            if file.endswith('.sol'):
                solidity_files.append(os.path.join(root, file))
    return solidity_files

def extract_openzeppelin_info(file_path: str) -> Optional[Tuple[str, str]]:
    """
    Extract version and file path from OpenZeppelin comment in Solidity file.
    Uses the actual file name instead of the one in the comment.
    
    Args:
        file_path (str): Path to the Solidity file
        
    Returns:
        Optional[Tuple[str, str]]: Tuple of (version, actual_file_path) or None if not found
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        # Check first 2 lines for OpenZeppelin comment
        for i in range(min(2, len(lines))):
            line = lines[i].strip()
            if 'OpenZeppelin' in line and 'Contracts' in line:
                # Extract version: looking for pattern like "v4.9.0" or "last updated v4.9.0"
                version_match = re.search(r'(?:last updated )?(v\d+\.\d+\.\d+)', line)
                if version_match:
                    version = version_match.group(1)
                    
                    # Use the actual file name instead of the one in comment
                    actual_file_name = os.path.basename(file_path)
                    
                    # Create path relative to contracts directory
                    contracts_index = file_path.find('/contracts/')
                    if contracts_index != -1:
                        relative_path = file_path[contracts_index + 11:]  # +11 to skip '/contracts/'
                        return version, relative_path
                    else:
                        # Fallback to just the file name if no contracts directory found
                        return version, actual_file_name
                        
        return None
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return None

def is_upgradeable_file(file_path: str) -> bool:
    """
    Check if the file is an upgradeable OpenZeppelin contract.
    
    Args:
        file_path (str): Path to the Solidity file
        
    Returns:
        bool: True if the file is an upgradeable contract, False otherwise
    """
    # Check if file path contains upgradeable-related directories or filename patterns
    upgradeable_indicators = ['upgradeable', 'lib', 'node_modules', 'gitmodules']
    file_path_lower = file_path.lower()
    
    return any(indicator in file_path_lower for indicator in upgradeable_indicators) and 'upgradeable' in file_path_lower

def get_reference_url(version: str, file_path: str, is_upgradeable: bool) -> str:
    """
    Generate the appropriate reference URL based on whether the file is upgradeable.
    
    Args:
        version (str): OpenZeppelin version (e.g., "v4.9.0")
        file_path (str): File path relative to contracts directory
        is_upgradeable (bool): Whether the file is an upgradeable contract
        
    Returns:
        str: Reference URL
    """
    if is_upgradeable:
        # For upgradeable contracts, use the upgradeable repository
        return f"https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts-upgradeable/refs/tags/{version}/contracts/{file_path}"
    else:
        # For regular contracts, use the main repository
        return f"https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/refs/tags/{version}/contracts/{file_path}"

def download_reference_file(version: str, file_path: str, is_upgradeable: bool = False) -> Optional[str]:
    """
    Download reference file from OpenZeppelin GitHub repository.
    
    Args:
        version (str): OpenZeppelin version (e.g., "v4.9.0")
        file_path (str): File path relative to contracts directory
        is_upgradeable (bool): Whether the file is an upgradeable contract
        
    Returns:
        Optional[str]: Reference file content or None if download failed
    """
    url = get_reference_url(version, file_path, is_upgradeable)
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error downloading reference file from {url}: {e}")
        return None

def read_local_file(file_path: str) -> str:
    """
    Read local Solidity file content.
    
    Args:
        file_path (str): Path to local file
        
    Returns:
        str: File content
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading local file {file_path}: {e}")
        return ""

def compare_files(local_content: str, reference_content: str) -> List[str]:
    """
    Compare local and reference file contents and return differences.
    
    Args:
        local_content (str): Local file content
        reference_content (str): Reference file content
        
    Returns:
        List[str]: List of differences as unified diff
    """
    local_lines = local_content.splitlines(keepends=True)
    reference_lines = reference_content.splitlines(keepends=True)
    
    diff = list(difflib.unified_diff(
        reference_lines,
        local_lines,
        fromfile='reference',
        tofile='local',
        lineterm=''
    ))
    
    return diff

def generate_report(file_path: str, version: str, differences: List[str], reference_url: str) -> tuple[str, str]:
    """
    Generate a report for the file comparison.
    
    Args:
        file_path (str): Path to the local file
        version (str): OpenZeppelin version
        differences (List[str]): List of differences
        reference_url (str): URL to reference file
        
    Returns:
        tuple[str, str]: Formatted report (text, markdown)
    """
    # Normalize file path to start from sourcecodes
    normalized_path = file_path
    sourcecodes_index = file_path.find('sourcecodes/')
    if sourcecodes_index != -1:
        normalized_path = file_path[sourcecodes_index:]
    
    # Text format
    if not differences:
        text_report = f"✓ {normalized_path} matches reference version {version}\n"
        md_report = f"| ✓ | `{normalized_path}` | {version} | No differences |\n"
        return text_report, md_report
    
    text_report = f"⚠️  {normalized_path} differs from reference version {version}\n"
    text_report += f"   Reference: {reference_url}\n"
    text_report += f"   Differences ({len(differences)} lines):\n"
    
    # Limit diff output to avoid overwhelming output
    if len(differences) > 50:
        text_report += "   (Showing first 25 and last 25 lines of differences)\n"
        text_report += "".join(differences[:25])
        text_report += "\n   ...\n"
        text_report += "".join(differences[-25:])
    else:
        text_report += "".join(differences)
    
    text_report += "\n" + "="*80 + "\n\n"
    
    # Markdown format with differences
    # Create a safe anchor name by replacing problematic characters
    anchor_name = normalized_path.replace('/', '-').replace('.', '-').replace('_', '-').replace('--', '-').replace('---', '-')
    # Remove any remaining problematic characters for HTML anchors
    import re
    anchor_name = re.sub(r'[^a-zA-Z0-9\-]', '', anchor_name)
    md_report = f"| ⚠️ | `{normalized_path}` | {version} | [View Differences](#differences-for-{anchor_name}) |\n"
    
    return text_report, md_report

def verify_openzeppelin_files(root_path: str, output_file: Optional[str] = None, contract_name: Optional[str] = None, contract_address: Optional[str] = None) -> None:
    """
    Main function to verify OpenZeppelin files in the project.
    
    Args:
        root_path (str): Root directory to search for Solidity files
        output_file (Optional[str]): File to write report to (if None, print to stdout)
        contract_name (Optional[str]): Contract name for reporting
        contract_address (Optional[str]): Contract address for reporting
    """
    contract_info = ""
    if contract_name and contract_address:
        contract_info = f"Contract: {contract_name} ({contract_address})\n"
    
    print(f"Searching for Solidity files in {root_path}...")
    solidity_files = find_solidity_files(root_path)
    print(f"Found {len(solidity_files)} Solidity files")
    
    reports = []
    md_reports = []
    verified_count = 0
    different_count = 0
    
    for file_path in solidity_files:
        # Extract OpenZeppelin info
        result = extract_openzeppelin_info(file_path)
        if result is None:
            continue
            
        version, oz_file_path = result
        
        # Check if this is an upgradeable file
        is_upgradeable = is_upgradeable_file(file_path)
        print(f"Found OpenZeppelin file: {file_path} (version: {version}, path: {oz_file_path}, upgradeable: {is_upgradeable})")
        
        # Download reference file with upgradeable check
        reference_content = download_reference_file(version, oz_file_path, is_upgradeable)
        if reference_content is None:
            print(f"  Failed to download reference file for {file_path}")
            continue
            
        # Read local file
        local_content = read_local_file(file_path)
        if not local_content:
            print(f"  Failed to read local file {file_path}")
            continue
            
        # Compare files
        differences = compare_files(local_content, reference_content)
        
        # Generate reference URL for report
        reference_url = get_reference_url(version, oz_file_path, is_upgradeable)
        
        # Generate report
        text_report, md_report = generate_report(file_path, version, differences, reference_url)
        reports.append(text_report)
        md_reports.append(md_report)
        
        if differences:
            different_count += 1
            print(f"  ⚠️  Differences found")
        else:
            verified_count += 1
            print(f"  ✓ No differences found")
    
    # Output results
    final_report = f"""
OpenZeppelin Verification Report
{'='*50}
{contract_info}Total OpenZeppelin files analyzed: {verified_count + different_count}
Files matching reference: {verified_count}
Files with differences: {different_count}

"""
    
    final_report += "\n".join(reports)
    
    # Generate markdown report
    md_report_content = f"""# OpenZeppelin Verification Report

## Summary
{contract_info}
- **Total OpenZeppelin files analyzed:** {verified_count + different_count}
- **Files matching reference:** {verified_count}
- **Files with differences:** {different_count}

## Detailed Results

| Status | File | Version | Result |
|--------|------|---------|--------|
"""
    
    md_report_content += "".join(md_reports)
    
    # Add detailed differences section
    if different_count > 0:
        md_report_content += "\n## Detailed Differences\n"
        for i, (file_path, text_report) in enumerate(zip(solidity_files, reports)):
            # Check if this file has differences (look for warning emoji)
            if "⚠️" in text_report:
                normalized_path = file_path
                sourcecodes_index = file_path.find('sourcecodes/')
                if sourcecodes_index != -1:
                    normalized_path = file_path[sourcecodes_index:]
                # Create consistent anchor name
                anchor_name = normalized_path.replace('/', '-').replace('.', '-').replace('_', '-').replace('--', '-').replace('---', '-')
                anchor_name = re.sub(r'[^a-zA-Z0-9\-]', '', anchor_name)
                md_report_content += f"\n### Differences for {normalized_path} <a id=\"differences-for-{anchor_name}\"></a>\n"
                md_report_content += "```\n"
                # Extract the differences part from text_report
                lines = text_report.split('\n')
                in_diff_section = False
                for line in lines:
                    if "Differences (" in line and "lines):" in line:
                        in_diff_section = True
                        continue
                    elif "="*80 in line:
                        break
                    elif in_diff_section and line.strip():
                        md_report_content += line + "\n"
                md_report_content += "```\n"
    
    if output_file:
        # Write text report
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(final_report)
        print(f"\nText report written to {output_file}")
        
        # Write markdown report
        md_output_file = output_file.replace('.txt', '.md') if output_file.endswith('.txt') else output_file + '.md'
        with open(md_output_file, 'w', encoding='utf-8') as f:
            f.write(md_report_content)
        print(f"Markdown report written to {md_output_file}")
    else:
        print(final_report)
        print("\n" + "="*50)
        print("MARKDOWN VERSION:")
        print("="*50)
        print(md_report_content)

def main():
    """
    Main entry point for the script.
    """
    parser = argparse.ArgumentParser(
        description="Verify OpenZeppelin contracts against reference implementations.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python openzeppelin_verifier.py --path ./sourcecodes
  python openzeppelin_verifier.py --path ./sourcecodes --output report.txt
        """
    )
    
    parser.add_argument(
        '--path', '-p',
        type=str,
        default='./sourcecodes',
        help='Root path to search for Solidity files (default: ./sourcecodes)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        help='Output file for report (if not specified, prints to stdout)'
    )
    
    args = parser.parse_args()
    
    verify_openzeppelin_files(args.path, args.output)

if __name__ == "__main__":
    main()
