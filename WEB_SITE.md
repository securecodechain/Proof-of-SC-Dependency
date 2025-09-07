# Smart Contract Dependency Analyzer - Web Site

A web application for analyzing smart contract dependencies and comparing them against reference implementations using OpenZeppelin contracts.

## Features

- **Contract Analysis**: Download and analyze smart contracts from various blockchain networks
- **Dependency Verification**: Compare contract dependencies against official OpenZeppelin reference implementations
- **AI-Powered Analysis**: Get AI-generated security assessments and recommendations
- **Multi-Chain Support**: Works with Ethereum, Base, Optimism, Arbitrum, BNB Chain, Polygon, and more
- **Interactive Web Interface**: User-friendly web interface with real-time progress tracking

## Prerequisites

- Python 3.8+
- pip package manager
- Node.js and npm (for any frontend development)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd contract-downloader
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables (optional):
Create a `.env` file with your Etherscan API key:
```bash
ETHERSCAN_API_KEY=your_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

## Usage

1. Start the Flask application:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Enter a contract address and select a chain to analyze

## Web Interface

The web application provides:

- **Contract Address Input**: Enter the smart contract address to analyze
- **Chain Selection**: Choose from supported blockchain networks
- **Sample Reports**: Quick demo with pre-existing analysis reports
- **Real-time Progress**: Visual progress tracking during analysis
- **Dual Report Display**: 
  - Non-AI results showing dependency verification
  - AI-powered security analysis and recommendations

## API Endpoints

- `GET /` - Serve the main web interface
- `GET /api/chains` - Get list of supported chains
- `POST /api/analyze` - Analyze a smart contract
- `GET /api/sample-reports` - Get sample analysis reports

## How It Works

1. **Contract Download**: Uses `contract_downloader.py` to fetch verified smart contract source code
2. **Dependency Verification**: Runs `openzeppelin_verifier.py` to compare dependencies against reference implementations
3. **AI Analysis**: Executes `ai_reporter.py` for AI-powered security assessment
4. **Results Display**: Shows both technical verification results and AI-generated analysis

## Supported Chains

The application supports all chains listed in `chains.json`, including:
- Ethereum Mainnet
- Base Mainnet and Sepolia Testnet
- Optimism Mainnet and Sepolia Testnet
- Arbitrum One and Nova Mainnets
- BNB Smart Chain
- Polygon Mainnet and Amoy Testnet
- And many more...

## Development

To modify the application:

1. Backend: Edit `app.py` for Flask routes and logic
2. Frontend: Modify `templates/index.html` for the web interface
3. Dependencies: Update `requirements.txt` for Python packages

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
