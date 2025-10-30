# Quick Start Guide

Get the EVM Chain Value Converter running in just a few minutes!

## 🚀 Fastest Start (Automated)

### Windows
```bash
start.bat
```

### macOS/Linux
```bash
chmod +x start.sh
./start.sh
```

The automated scripts will:
- ✅ Check prerequisites
- ✅ Create virtual environments
- ✅ Install all dependencies
- ✅ Start both backend and frontend servers

## 📋 Manual Start (3 Steps)

### Step 1: Start Backend

```bash
# Windows
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python api.py

# macOS/Linux
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python api.py
```

Backend will run at: http://localhost:8000

### Step 2: Start Frontend (in a new terminal)

```bash
cd frontend

# Using pnpm (recommended)
pnpm install
pnpm dev

# Or using npm
npm install
npm run dev
```

Frontend will run at: http://localhost:5173

### Step 3: Open in Browser

Navigate to http://localhost:5173

## 🎯 Quick Test

Once running, try these conversions:

1. **1 ETH to all units**
   - Amount: `1`
   - Unit: `ETH`
   - Token: `ETH`
   - Result: 1,000,000,000 Gwei = 1,000,000,000,000,000,000 Wei

2. **50 Gwei gas price**
   - Amount: `50`
   - Unit: `Gwei`
   - Token: `ETH`
   - Result: 50,000,000,000 Wei = 0.00000005 ETH

3. **1.5 BNB**
   - Amount: `1.5`
   - Unit: `BNB`
   - Token: `BNB`
   - Result: 1,500,000,000 Gwei = 1,500,000,000,000,000,000 Wei

## 📚 Next Steps

- Check the full [README.md](README.md) for detailed documentation
- View API docs at http://localhost:8000/docs
- Explore the code in `frontend/src/App.tsx`

## 🔧 Troubleshooting

### Backend won't start
- Ensure Python 3.11+ is installed: `python --version`
- Try: `pip install --upgrade pip`
- Check if port 8000 is available

### Frontend won't start
- Ensure Node.js 18+ is installed: `node --version`
- Try: `rm -rf node_modules && npm install`
- Check if port 5173 is available

### CORS errors
- Ensure backend is running on port 8000
- Check browser console for specific errors
- Verify CORS settings in `backend/api.py`

## 💡 Tips

- Use **pnpm** instead of npm for faster installs
- Backend auto-reloads on code changes
- Frontend has Hot Module Replacement (HMR)
- Check the network tab in DevTools to debug API calls

