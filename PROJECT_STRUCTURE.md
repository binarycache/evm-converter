# Project Structure

## Overview

This is a full-stack web application for converting cryptocurrency values between different units (Wei, Gwei, Token) for EVM-compatible blockchains.

## Directory Layout

```
evm-chain-value-converter/
│
├── backend/                    # FastAPI Backend
│   ├── api.py                 # Main FastAPI application
│   ├── requirements.txt       # Python dependencies
│   └── (venv/)               # Virtual environment (created on setup)
│
├── frontend/                   # React + TypeScript Frontend
│   ├── public/
│   │   └── vite.svg          # App icon
│   ├── src/
│   │   ├── App.tsx           # Main React component
│   │   ├── App.css           # Component-specific styles
│   │   ├── main.tsx          # React entry point
│   │   └── index.css         # Global styles
│   ├── index.html            # HTML template
│   ├── package.json          # Node dependencies
│   ├── vite.config.ts        # Vite configuration
│   ├── tsconfig.json         # TypeScript config for app
│   ├── tsconfig.node.json    # TypeScript config for Vite
│   ├── eslint.config.js      # ESLint configuration
│   ├── .gitignore            # Frontend-specific git ignores
│   └── (node_modules/)       # Dependencies (created on install)
│
├── evm_converter.py           # Core conversion logic (reusable module)
├── README.md                  # Full project documentation
├── QUICKSTART.md              # Quick setup guide
├── PROJECT_STRUCTURE.md       # This file
├── .gitignore                 # Root git ignore
├── start.sh                   # Unix/Linux/macOS startup script
└── start.bat                  # Windows startup script
```

## Technology Stack

### Backend Stack
```
Python 3.11+
├── FastAPI 0.118.2           # Web framework
├── Uvicorn 0.32.1            # ASGI server
├── Pydantic 2.10.5           # Data validation
└── Python Decimal            # Precise calculations
```

### Frontend Stack
```
Node.js 18+
├── React 18.3.1              # UI library
├── TypeScript 5.6.2          # Type safety
├── Vite 6.0.5                # Build tool
└── CSS3                      # Styling (with CSS variables)
```

## Component Architecture

### Backend Components

```
api.py
├── FastAPI App
│   ├── CORS Middleware        # Cross-origin requests
│   ├── Root Endpoint (/)      # API info
│   ├── Health Check (/health) # Status check
│   └── Convert Endpoint       # Main conversion logic
│       ├── ConversionRequest  # Pydantic input model
│       └── ConversionResponse # Pydantic output model
└── evm_converter module
    └── convert_evm_units()    # Core conversion function
```

### Frontend Components

```
frontend/src/
├── main.tsx                   # React app initialization
│   └── StrictMode wrapper
│       └── App component
└── App.tsx                    # Main application
    ├── State Management
    │   ├── amount (input value)
    │   ├── unit (conversion unit)
    │   ├── token (token name)
    │   ├── result (API response)
    │   ├── error (error messages)
    │   └── loading (loading state)
    ├── UI Sections
    │   ├── Header (title + subtitle)
    │   ├── Input Form
    │   │   ├── Amount input
    │   │   ├── Unit selector
    │   │   └── Token selector
    │   ├── Convert Button
    │   ├── Error Display
    │   └── Results Display
    │       ├── Wei value
    │       ├── Gwei value
    │       └── Token value
    └── API Integration
        └── fetch('/convert')
```

## Data Flow

```
User Input
    ↓
[Frontend State] (useState hooks)
    ↓
[Validation] (client-side)
    ↓
[HTTP POST] → /convert endpoint
    ↓
[Backend Validation] (Pydantic)
    ↓
[Core Logic] (evm_converter.py)
    ↓
[Response] (JSON with Decimal strings)
    ↓
[Frontend Display] (formatted results)
```

## API Contract

### Request Schema
```typescript
{
  amount: number | string,  // Value to convert
  unit: string,             // 'wei' | 'gwei' | 'token' | 'eth' | 'bnb'
  token: string             // 'ETH' | 'BNB' | 'MATIC' | 'AVAX' | 'FTM'
}
```

### Response Schema
```typescript
{
  wei: number,              // Integer value in Wei
  gwei: string,             // Decimal string in Gwei
  token: string,            // Decimal string in Token
  token_name: string        // Uppercase token name
}
```

## Port Configuration

| Service  | Port | URL                      | Purpose           |
|----------|------|--------------------------|-------------------|
| Backend  | 8000 | http://localhost:8000    | FastAPI API       |
| Frontend | 5173 | http://localhost:5173    | Vite dev server   |

## Build & Deploy

### Development
- Backend: `uvicorn api:app --reload`
- Frontend: `vite` (or `pnpm dev`)

### Production
- Backend: `uvicorn api:app --workers 4`
- Frontend: `vite build` → static files in `dist/`

## Testing Strategy

### Backend Testing
```python
# Unit tests for evm_converter.py
pytest tests/test_converter.py

# API integration tests
pytest tests/test_api.py
```

### Frontend Testing
```typescript
// Component tests with Vitest
vitest run

// E2E tests (future)
playwright test
```

## Security Considerations

1. **Input Validation**: Both frontend and backend validate inputs
2. **CORS**: Restricted to localhost during development
3. **Type Safety**: TypeScript + Pydantic ensure type correctness
4. **No Secrets**: No API keys or sensitive data required
5. **Decimal Precision**: Uses Decimal type to prevent float errors

## Performance Optimizations

### Backend
- Async FastAPI endpoints (future support)
- Decimal caching for common values (future)
- Connection pooling (if database added)

### Frontend
- React StrictMode for development checks
- Vite's HMR for fast refresh
- Minimal dependencies
- CSS-only styling (no heavy UI libraries)

## Extension Points

### Easy Additions
1. Add more EVM chains (just update dropdown)
2. Add historical conversion rates (add API endpoint)
3. Add gas calculation features (extend converter)
4. Add batch conversions (modify API)
5. Add conversion history (add state management)

### Future Enhancements
1. Database for conversion history
2. User authentication
3. Real-time gas price fetching
4. Multiple currency support
5. Mobile app (React Native)

## Dependencies Update

### Backend
```bash
pip list --outdated
pip install --upgrade -r requirements.txt
```

### Frontend
```bash
pnpm outdated
pnpm update
```

## Environment Variables

### Backend (.env - optional)
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)
- `ALLOWED_ORIGINS`: CORS origins

### Frontend (.env - optional)
- `VITE_API_URL`: Backend URL (default: http://localhost:8000)

## Troubleshooting Guide

### Common Issues

1. **Port already in use**
   - Change port in config files
   - Kill existing process

2. **CORS errors**
   - Check backend CORS settings
   - Verify frontend API URL

3. **Module not found**
   - Reinstall dependencies
   - Check Python path

4. **Build fails**
   - Clear cache: `rm -rf node_modules/.vite`
   - Reinstall: `pnpm install --force`

## Development Workflow

```bash
# 1. Clone/setup
git clone <repo>
cd evm-chain-value-converter

# 2. Start backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python api.py

# 3. Start frontend (new terminal)
cd frontend
pnpm install
pnpm dev

# 4. Open browser
# http://localhost:5173

# 5. Make changes
# - Backend auto-reloads with uvicorn --reload
# - Frontend has HMR via Vite

# 6. Test
pytest backend/tests/
pnpm test  # in frontend/

# 7. Build for production
cd frontend
pnpm build
```

## License

MIT License - See main README.md for details

