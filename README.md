# EVM Chain Value Converter

A modern web application for converting cryptocurrency values between Wei, Gwei, and Token units for any EVM-compatible blockchain (Ethereum, BNB Smart Chain, Polygon, Avalanche, etc.).

## Features

- 🔄 Convert between Wei, Gwei, and Token units
- ⛓️ Support for all EVM-compatible chains (ETH, BNB, MATIC, AVAX, FTM, etc.)
- 🎨 Beautiful, modern UI with dark theme
- ⚡ Fast and responsive React frontend
- 🚀 High-performance FastAPI backend
- 🔒 Type-safe with TypeScript and Pydantic
- 📱 Mobile-friendly responsive design

## Architecture

### Backend (FastAPI + Python)
- **Framework**: FastAPI 0.118.2
- **Type Safety**: Pydantic v2 models
- **CORS**: Enabled for local development
- **Precision**: Uses Python's Decimal for accurate calculations

### Frontend (React + TypeScript + Vite)
- **Framework**: React 18.3
- **Build Tool**: Vite 6.0
- **Language**: TypeScript with strict mode
- **Styling**: Modern CSS with CSS variables
- **State Management**: React hooks (useState)

## Project Structure

```
.
├── backend/
│   ├── api.py              # FastAPI application
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.tsx        # Main React component
│   │   ├── App.css        # Component styles
│   │   ├── main.tsx       # React entry point
│   │   └── index.css      # Global styles
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   ├── tsconfig.json
│   └── tsconfig.node.json
├── evm_converter.py       # Core conversion logic
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.11+
- Node.js 18+
- pnpm (recommended) or npm

### Backend Setup

1. Create a virtual environment and install dependencies:

```bash
cd backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

2. Start the FastAPI server:

```bash
# From the backend directory
python api.py

# Or use uvicorn directly
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
- API Documentation: `http://localhost:8000/docs`
- Alternative Docs: `http://localhost:8000/redoc`

### Frontend Setup

1. Install dependencies:

```bash
cd frontend

# Using pnpm (recommended)
pnpm install

# Or using npm
npm install
```

2. Start the development server:

```bash
# Using pnpm
pnpm dev

# Or using npm
npm run dev
```

The app will be available at `http://localhost:5173`

## Usage

1. **Start both servers** (backend on port 8000, frontend on port 5173)
2. **Open your browser** to `http://localhost:5173`
3. **Enter an amount** to convert
4. **Select the source unit** (Wei, Gwei, Token, ETH, BNB)
5. **Select the token name** for labeling (ETH, BNB, MATIC, AVAX, FTM)
6. **Click Convert** or press Enter
7. **View the results** in all three formats

### Example Conversions

- **1 ETH** = 1,000,000,000 Gwei = 1,000,000,000,000,000,000 Wei
- **50 Gwei** = 50,000,000,000 Wei = 0.00000005 ETH
- **1,500,000,000,000,000,000 Wei** = 1500000000 Gwei = 1.5 ETH

## API Endpoints

### `POST /convert`

Convert values between different EVM units.

**Request Body:**
```json
{
  "amount": 1.5,
  "unit": "eth",
  "token": "ETH"
}
```

**Response:**
```json
{
  "wei": 1500000000000000000,
  "gwei": "1500000000",
  "token": "1.5",
  "token_name": "ETH"
}
```

### `GET /health`

Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## Development

### Backend Development

```bash
# Run with auto-reload
uvicorn api:app --reload --host 0.0.0.0 --port 8000

# Run tests (if available)
pytest
```

### Frontend Development

```bash
# Development server with HMR
pnpm dev

# Type checking
pnpm run build

# Lint code
pnpm run lint
```

## Building for Production

### Backend

```bash
# Install production dependencies
pip install -r backend/requirements.txt

# Run with production server
uvicorn api:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend

```bash
cd frontend

# Build for production
pnpm build

# Preview production build
pnpm preview
```

The built files will be in `frontend/dist/`

## Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Pydantic**: Data validation using Python type hints
- **Uvicorn**: Lightning-fast ASGI server
- **Decimal**: Precise decimal arithmetic for financial calculations

### Frontend
- **React**: UI library for building user interfaces
- **TypeScript**: Type-safe JavaScript
- **Vite**: Next-generation frontend tooling
- **CSS3**: Modern styling with custom properties

## Conversion Logic

All EVM-compatible chains use the same unit structure:
- 1 Token = 10^18 Wei (1,000,000,000,000,000,000)
- 1 Gwei = 10^9 Wei (1,000,000,000)
- 1 Token = 10^9 Gwei (1,000,000,000)

This means the converter works identically for:
- Ethereum (ETH)
- BNB Smart Chain (BNB)
- Polygon (MATIC)
- Avalanche (AVAX)
- Fantom (FTM)
- And any other EVM-compatible chain

## License

MIT License - feel free to use this project for your own purposes!

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues or questions, please open an issue on the repository.

