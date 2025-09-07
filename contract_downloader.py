#!/usr/bin/env python3
"""
Contract Downloader 
A CLI tool to download verified smart contract source code from chains;
Ethereum, Rise Testnet, Base, Optimism, Arbitrum, BNB Chain, Polygon, Avalanche, Fantom, etc.
"""

import argparse
import json
import os
import sys
import requests
from pathlib import Path
import time
from typing import Dict, Any, Optional
import urllib.parse
from dotenv import load_dotenv
import hashlib
import difflib
import subprocess

# Spinner simülasyonu için basit bir sınıf
class Spinner:
    def __init__(self, text=""):
        self.text = text
        self.running = False
        self.states = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        self.current = 0
        
    def start(self):
        self.running = True
        print(f"{self.states[0]} {self.text}", end="", flush=True)
        
    def update(self, text):
        self.text = text
        self.current = (self.current + 1) % len(self.states)
        print(f"\r{self.states[self.current]} {self.text}", end="", flush=True)
        
    def succeed(self, text):
        print(f"\r✓ {text}")
        
    def fail(self, text):
        print(f"\r✗ {text}")

def load_chains_config() -> tuple[Dict[str, str], Dict[str, str]]:
    """
    Load chainids from chains.json file.
    """
    try:
        with open('chains.json', 'r') as f:
            chain_id_map = json.load(f)
        
        # Create reverse map (chain_id -> chain_name)
        chain_name_map = {}
        for name, id_val in chain_id_map.items():
            if id_val not in chain_name_map:
                chain_name_map[id_val] = name
                
        return chain_id_map, chain_name_map
    except FileNotFoundError:
        print("Error: chains.json file not found!")
        sys.exit(1)
    except json.JSONDecodeError:
        print("Error: Invalid JSON in chains.json file!")
        sys.exit(1)

def ensure_directory_exists(dir_path: str) -> None:
    """
    Ensures a directory exists, creating it if necessary.
    """
    try:
        os.makedirs(dir_path, exist_ok=True)
    except Exception as e:
        raise e

def parse_source_code(api_result: Dict[str, Any]) -> Dict[str, Any]:
    """
    Parses the SourceCode field from the API response.
    It can be a single string of code, a JSON object string, or a double-braced JSON object string.
    """
    source_code = api_result.get('SourceCode', '')
    contract_name = api_result.get('ContractName', 'Contract')
    additional_sources = api_result.get('additionalSources', [])
    
    if not source_code or source_code.strip() == "":
        raise Exception("SourceCode field is empty in the API response.")
    
    # Handle Standard-JSON-Input format, which is a stringified JSON.
    if source_code.startswith("{"):
        try:
            json_string = source_code
            if source_code.startswith("{{") and source_code.endswith("}}"):
                json_string = source_code[1:-1]
            
            parsed_json = json.loads(json_string)
            
            # Standard JSON Input has a `sources` field.
            if 'sources' in parsed_json:
                return parsed_json
            # Some explorers might return the sources map directly.
            return {'sources': parsed_json}
        except json.JSONDecodeError:
            # It's not a valid JSON string, so we'll treat it as a single file below.
            pass
    
    # Handle single-file contract source code.
    sources = {
        f"{contract_name or 'Contract'}.sol": {
            'content': source_code
        }
    }
    
    # Add additional sources for Rise Testnet
    if additional_sources and isinstance(additional_sources, list):
        for source in additional_sources:
            if 'file_path' in source and 'source_code' in source:
                sources[source['file_path']] = {
                    'content': source['source_code']
                }
    
    return {'sources': sources}

def print_success_summary(summary_data: Dict[str, Any]) -> None:
    """
    Prints a formatted summary table to the console.
    """
    contract_name = summary_data['contractName']
    chain_name = summary_data['chainName']
    chain_id = summary_data['chainId']
    file_count = summary_data['fileCount']
    output_dir = summary_data['outputDir']
    
    # Simple table format
    print("\n" + "="*50)
    print("CONTRACT DOWNLOAD SUMMARY")
    print("="*50)
    print(f"Contract Name     : {contract_name}")
    print(f"Chain             : {chain_name}")
    print(f"Chain ID          : {chain_id}")
    print(f"Files Downloaded  : {file_count}")
    print(f"Output Directory  : {os.path.relpath(output_dir, os.getcwd()) or '.'}")
    print("="*50)

def resolve_chain(chain_identifier: str, chain_id_map: Dict[str, str], chain_name_map: Dict[str, str]) -> tuple[str, str]:
    """
    Resolve chain ID and name from identifier.
    """
    chain_id = chain_id_map.get(chain_identifier.lower(), chain_identifier)
    chain_name = chain_name_map.get(chain_id, f"Chain {chain_id}")
    
    if not chain_id.isdigit():
        raise Exception(f'Invalid chain: "{chain_identifier}". See documentation for supported chains.')
    
    return chain_id, chain_name

def fetch_contract_data(chain_id: str, address: str, api_key: str, module: str, action: str) -> Dict[str, Any]:
    """
    Fetch contract data from Etherscan API.
    """
    rise_testnet_chain_id = "11155931"
    citrea_testnet_chain_id = "62298"
    
    if chain_id == rise_testnet_chain_id:
        # Rise Testnet API call - only requires contract address
        rise_api_url = f"https://explorer.testnet.riselabs.xyz/api/v2/smart-contracts/{address}"
        response = requests.get(rise_api_url)
        response.raise_for_status()
        
        # Handle Rise Testnet response format - different from Etherscan
        rise_data = response.json()
        result = {
            'SourceCode': rise_data.get('source_code', ''),
            'ContractName': rise_data.get('name', ''),
            'ABI': json.dumps(rise_data.get('abi', [])) if rise_data.get('abi') else None,
            'additionalSources': rise_data.get('additional_sources', [])
        }
    elif chain_id == citrea_testnet_chain_id:
        # Citrea Testnet API call - only requires contract address
        citrea_api_url = f"https://explorer.testnet.citrea.xyz/api/v2/smart-contracts/{address}"
        response = requests.get(citrea_api_url)
        response.raise_for_status()
        
        # Handle Citrea Testnet response format - similar to Rise
        citrea_data = response.json()
        result = {
            'SourceCode': citrea_data.get('source_code', ''),
            'ContractName': citrea_data.get('name', ''),
            'ABI': json.dumps(citrea_data.get('abi', [])) if citrea_data.get('abi') else None,
            'additionalSources': citrea_data.get('additional_sources', [])
        }
    else:
        # Standard Etherscan API call
        params = {
            'chainid': chain_id,
            'module': module,
            'action': action,
            'address': address,
            'apikey': api_key
        }
        response = requests.get("https://api.etherscan.io/v2/api", params=params)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get('status') != '1':
            raise Exception(f"API Error: {data.get('message', 'Unknown error')} - {data.get('result', 'No result')}")
        
        result = data.get('result', [{}])[0] if isinstance(data.get('result'), list) else data.get('result', {})
    
    if not result:
        raise Exception("API response is empty. The contract might not be verified.")
    
    return result

def download_contract_files(source_code_object: Dict[str, Any], output_dir: str, contract_name: str) -> int:
    """
    Contract files to output directory.
    Returns the number of files downloaded.
    """
    root_dir = os.path.join(os.path.abspath(output_dir), contract_name)
    ensure_directory_exists(root_dir)
    
    sources = source_code_object.get('sources', {})
    file_entries = list(sources.items())
    
    for file_path, source in file_entries:
        full_path = os.path.join(root_dir, file_path)
        dir_name = os.path.dirname(full_path)
        ensure_directory_exists(dir_name)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(source.get('content', ''))
    
    return len(file_entries)

def main(argv=None):
    """
    Main application logic.
    """
    import sys  # Import sys here to ensure it's available
    if argv is None:
        argv = sys.argv[1:]
    
    # Load environment variables
    load_dotenv()
    
    # Load chain configurations
    chain_id_map, chain_name_map = load_chains_config()
    
    # Setup argument parser
    parser = argparse.ArgumentParser(
        description="Download verified smart contract source code from Etherscan-like explorers.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  contract_downloader.py --address 0x... --chainid ethereum
  contract_downloader.py -a 0x... -c base -o ./contracts
  contract_downloader.py --address 0x... --apikey YOUR_API_KEY
        """
    )
    
    parser.add_argument(
        '--address', '-a',
        type=str,
        required=True,
        help='The contract address to download.'
    )
    
    parser.add_argument(
        '--chainid', '-c', '--cid',
        type=str,
        default='1',
        help='Chain ID or name (e.g., "1", "ethereum", "8453", "base").'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        default='./sourcecodes',
        help='The output directory for the contract files.'
    )
    
    parser.add_argument(
        '--apikey', '-k',
        type=str,
        help='Your Etherscan API key. Can also be set via ETHERSCAN_API_KEY environment variable.'
    )
    
    parser.add_argument(
        '--module', '-m',
        type=str,
        default='contract',
        help='API module to use.'
    )
    
    parser.add_argument(
        '--action',
        type=str,
        default='getsourcecode',
        help='API action to use.'
    )
    
    parser.add_argument(
        '--verify-oz', '-v',
        action='store_true',
        help='Verify OpenZeppelin contracts after download'
    )
    
    parser.add_argument(
        '--oz-report', '-r',
        type=str,
        help='Output file for OpenZeppelin verification report'
    )
    
    args = parser.parse_args(argv)
    
    # Setup spinner
    spinner = Spinner("Initializing...")
    spinner.start()
    
    try:
        # Get API key
        preset_api_keys = [
            "XXFTA7Y4FETMBYA6UBYNQDC6HTF4KBWJBC",
        ]
        
        api_key = args.apikey or os.getenv('ETHERSCAN_API_KEY')
        if not api_key:
            import random
            api_key = random.choice(preset_api_keys)
            print("Etherscan API key not found, using a random preset key.")
            print("Note: For better rate limits, set ETHERSCAN_API_KEY in .env file")
        
        # Resolve chain
        spinner.update("Resolving chain information...")
        chain_id, chain_name = resolve_chain(args.chainid, chain_id_map, chain_name_map)
        
        # Fetch data from API
        spinner.update(f"Fetching contract {args.address} from {chain_name}...")
        result = fetch_contract_data(chain_id, args.address, api_key, args.module, args.action)
        
        # Parse source code
        spinner.update("Parsing contract source code...")
        source_code_object = parse_source_code(result)
        
        if not source_code_object.get('sources') or len(source_code_object['sources']) == 0:
            raise Exception('Parsed source code does not contain a "sources" field.')
        
        # Download files with new naming convention
        contract_name = result.get('ContractName', 'Contract')
        contract_address = args.address
        output_dir_name = f"{contract_name}_{contract_address}"
        spinner.update(f"Downloading files to {os.path.join(args.output, output_dir_name)}...")
        file_count = download_contract_files(source_code_object, args.output, output_dir_name)
        
        # Report success
        spinner.succeed(f"Successfully downloaded {file_count} source file(s).")
        
        print_success_summary({
            'contractName': contract_name,
            'chainName': chain_name,
            'chainId': chain_id,
            'fileCount': file_count,
            'outputDir': os.path.join(os.path.abspath(args.output), contract_name)
        })
        
        # OpenZeppelin verification if requested
        if args.verify_oz:
            spinner.update("Verifying OpenZeppelin contracts...")
            try:
                import importlib.util
                import sys
                
                # Check if openzeppelin_verifier.py exists
                oz_verifier_path = os.path.join(os.path.dirname(__file__), 'openzeppelin_verifier.py')
                if os.path.exists(oz_verifier_path):
                    # Add the directory to Python path
                    sys.path.append(os.path.dirname(oz_verifier_path))
                    
                    # Import the verify function
                    spec = importlib.util.spec_from_file_location("openzeppelin_verifier", oz_verifier_path)
                    oz_module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(oz_module)
                    
                    # Run verification with contract info
                    output_dir = os.path.join(os.path.abspath(args.output), output_dir_name)
                    oz_module.verify_openzeppelin_files(output_dir, args.oz_report, contract_name, contract_address)
                    spinner.succeed("OpenZeppelin verification completed")
                else:
                    print("Warning: openzeppelin_verifier.py not found. Skipping verification.")
            except Exception as oz_error:
                print(f"Warning: OpenZeppelin verification failed: {oz_error}")
        
    except Exception as e:
        spinner.fail(f"Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
