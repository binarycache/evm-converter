import { useState } from 'react'
import './App.css'

interface ConversionResult {
  wei: number
  gwei: string
  token: string
  token_name: string
}

interface ConversionError {
  message: string
}

function App() {
  const [amount, setAmount] = useState<string>('')
  const [unit, setUnit] = useState<string>('eth')
  const [token, setToken] = useState<string>('ETH')
  const [result, setResult] = useState<ConversionResult | null>(null)
  const [error, setError] = useState<string>('')
  const [loading, setLoading] = useState<boolean>(false)

  const handleConvert = async () => {
    // Validation
    if (!amount || amount.trim() === '') {
      setError('Please enter an amount')
      return
    }

    const numAmount = parseFloat(amount)
    if (isNaN(numAmount)) {
      setError('Please enter a valid number')
      return
    }

    if (numAmount < 0) {
      setError('Amount cannot be negative')
      return
    }

    setError('')
    setLoading(true)

    try {
      // Use Vite dev server proxy to avoid CORS and environment-specific hosts
      const response = await fetch('/api/convert', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          // Send amount as string to preserve precision and avoid float pitfalls on backend
          amount: amount,
          unit: unit,
          token: token,
        }),
      })

      if (!response.ok) {
        // Try to read FastAPI error shape { detail: string } first, then fallback
        const errorData = (await response.json().catch(() => ({}))) as (Partial<ConversionError> & { detail?: string })
        const detail = errorData.detail ?? errorData.message
        throw new Error(detail || `Conversion failed (HTTP ${response.status})`)
      }

      const data: ConversionResult = await response.json()
      setResult(data)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to connect to API')
      setResult(null)
    } finally {
      setLoading(false)
    }
  }

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      handleConvert()
    }
  }

  const popularTokens = [
    { value: 'ETH', label: 'Ethereum (ETH)' },
    { value: 'BNB', label: 'BNB Smart Chain (BNB)' },
    { value: 'MATIC', label: 'Polygon (MATIC)' },
    { value: 'AVAX', label: 'Avalanche (AVAX)' },
    { value: 'FTM', label: 'Fantom (FTM)' },
  ]

  const units = [
    { value: 'wei', label: 'Wei' },
    { value: 'gwei', label: 'Gwei' },
    { value: 'token', label: 'Token' },
    { value: 'eth', label: 'ETH' },
    { value: 'bnb', label: 'BNB' },
  ]

  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1 className="title">⛓️ EVM Chain Value Converter</h1>
          <p className="subtitle">
            Convert between Wei, Gwei, and Token units for any EVM-compatible blockchain
          </p>
        </header>

        <div className="card">
          <div className="form-group">
            <label htmlFor="amount" className="label">
              Amount
            </label>
            <input
              id="amount"
              type="text"
              className="input"
              placeholder="Enter amount (e.g., 1.5)"
              value={amount}
              onChange={(e) => setAmount(e.target.value)}
              onKeyPress={handleKeyPress}
            />
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="unit" className="label">
                From Unit
              </label>
              <select
                id="unit"
                className="select"
                value={unit}
                onChange={(e) => setUnit(e.target.value)}
              >
                {units.map((u) => (
                  <option key={u.value} value={u.value}>
                    {u.label}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="token" className="label">
                Token
              </label>
              <select
                id="token"
                className="select"
                value={token}
                onChange={(e) => setToken(e.target.value)}
              >
                {popularTokens.map((t) => (
                  <option key={t.value} value={t.value}>
                    {t.label}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <button
            className="button"
            onClick={handleConvert}
            disabled={loading}
          >
            {loading ? 'Converting...' : 'Convert'}
          </button>

          {error && (
            <div className="error">
              <strong>Error:</strong> {error}
            </div>
          )}

          {result && (
            <div className="results">
              <h2 className="results-title">Conversion Results</h2>
              <div className="result-grid">
                <div className="result-item">
                  <span className="result-label">Wei</span>
                  <span className="result-value">{result.wei.toLocaleString()}</span>
                </div>
                <div className="result-item">
                  <span className="result-label">Gwei</span>
                  <span className="result-value">{result.gwei}</span>
                </div>
                <div className="result-item">
                  <span className="result-label">{result.token_name}</span>
                  <span className="result-value">{result.token}</span>
                </div>
              </div>
            </div>
          )}
        </div>

        <footer className="footer">
          <p>
            Works with all EVM-compatible chains: Ethereum, BNB Smart Chain, Polygon, 
            Avalanche, Fantom, and more!
          </p>
        </footer>
      </div>
    </div>
  )
}

export default App

