# Smart Contract Dependency Analyzer

A comprehensive tool for analyzing smart contract dependencies and comparing them against reference implementations.

## Components

- **Contract Downloader**: Download verified smart contract source code from multiple blockchain networks
- **OpenZeppelin Verifier**: Compare contract dependencies against official OpenZeppelin reference implementations
- **AI Reporter**: Generate AI-powered security assessments and recommendations
- **Web Interface**: User-friendly web application for easy analysis (see WEB_SITE.md)

## Prerequisites

- Python 3.8+
- pip package manager

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables (optional):
Create a `.env` file with your API keys:
```bash
ETHERSCAN_API_KEY=your_etherscan_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

## Usage

### Command Line Interface

1. **Download Contract**:
```bash
python contract_downloader.py --address <contract_address> --chainid <chain_id_or_name>
```

2. **Verify OpenZeppelin Dependencies**:
```bash
python openzeppelin_verifier.py --path ./sourcecodes --output verification_report.txt
```

3. **AI Analysis**:
```bash
python ai_reporter.py --report verification_report.txt --type security --output ai_analysis.txt
```

## Main Scripts

- `contract_downloader.py`: Downloads smart contract source code
- `openzeppelin_verifier.py`: Verifies OpenZeppelin contract dependencies
- `ai_reporter.py`: Generates AI-powered analysis reports
- `app.py`: Flask web application (see WEB_SITE.md for details)

## Supported Chains

See `chains.json` for the complete list of supported blockchain networks.

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
