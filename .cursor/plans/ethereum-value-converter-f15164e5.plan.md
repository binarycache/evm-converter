<!-- f15164e5-fef3-4507-a6e7-d70b97fff184 6acaa45f-5acc-4a44-9e5a-9764ddef1b1e -->
# EVM Chain Value Converter

Create a standalone Python module for converting between EVM chain units (Wei, Gwei, Token) supporting ETH, BNB, and any EVM-compatible chain without external dependencies.

## Implementation Details

**File to create:** `evm_converter.py`

### Core Function

- `convert_evm_units(amount, unit, token='ETH')` - Takes amount (int/float/Decimal), unit ('wei'/'gwei'/'token'), and optional token name
- Returns dict with keys: `{'wei': int, 'gwei': Decimal, 'token': Decimal, 'token_name': str}`
- Uses `Decimal` for precision (following web3.py conventions)
- Works for ETH, BNB, and any EVM-compatible chain (same conversion math)

### Conversion Constants

- 1 Token (ETH/BNB/etc) = 10^18 Wei
- 1 Gwei = 10^9 Wei
- 1 Token = 10^9 Gwei

### Features

- Full type hints (Python 3.11+)
- Input validation (raise ValueError for invalid units)
- Case-insensitive unit and token names
- Supports 'eth', 'bnb', and generic 'token' as unit names
- Docstrings with usage examples
- No external dependencies (pure Python stdlib)

### File Structure

```python
from decimal import Decimal

def convert_evm_units(
    amount: int | float | Decimal, 
    unit: str, 
    token: str = 'ETH'
) -> dict[str, int | Decimal | str]:
    """Convert EVM chain value between Wei, Gwei, and Token (ETH/BNB/etc)."""
    # Implementation with conversion logic
    pass
```

## Testing Approach

Include a `__main__` block with example conversions demonstrating:

- 1 ETH → Wei, Gwei, Token
- 1 BNB → Wei, Gwei, Token  
- 20 Gwei → all formats (ETH)
- 1500000000000000000 Wei → all formats (BNB)