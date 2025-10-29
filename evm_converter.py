"""
EVM Chain Value Converter

A module for converting cryptocurrency values between Wei, Gwei, and Token units
for EVM-compatible blockchains (Ethereum, BNB Smart Chain, etc.).

All EVM chains use the same conversion factors:
- 1 Token (ETH/BNB/etc) = 10^18 Wei
- 1 Gwei = 10^9 Wei
- 1 Token = 10^9 Gwei
"""

from decimal import Decimal


def convert_evm_units(
    amount: int | float | Decimal, 
    unit: str, 
    token: str = 'ETH'
) -> dict[str, int | Decimal | str]:
    """
    Convert EVM chain value between Wei, Gwei, and Token units.
    
    This function works for any EVM-compatible chain (Ethereum, BNB Smart Chain, 
    Base, Polygon, etc.) as they all share the same unit conversion structure.
    
    Args:
        amount: The amount to convert (int, float, or Decimal)
        unit: The source unit - 'wei', 'gwei', or 'token' (also accepts specific 
              token names like 'eth', 'bnb', case-insensitive)
        token: The token name for labeling (default: 'ETH')
    
    Returns:
        Dictionary containing:
            - 'wei': int - The value in Wei (smallest unit)
            - 'gwei': Decimal - The value in Gwei
            - 'token': Decimal - The value in token units (ETH/BNB/etc)
            - 'token_name': str - The token name (uppercase)
    
    Raises:
        ValueError: If unit is not recognized or amount is negative
    
    Examples:
        >>> result = convert_evm_units(1, 'eth')
        >>> result['wei']
        1000000000000000000
        >>> result['gwei']
        Decimal('1000000000')
        >>> result['token']
        Decimal('1')
        
        >>> result = convert_evm_units(20, 'gwei', token='BNB')
        >>> result['wei']
        20000000000
        >>> result['token']
        Decimal('0.00000002')
        >>> result['token_name']
        'BNB'
        
        >>> result = convert_evm_units(1500000000000000000, 'wei')
        >>> result['token']
        Decimal('1.5')
    """
    # Conversion constants
    WEI_PER_GWEI = 10 ** 9
    WEI_PER_TOKEN = 10 ** 18
    
    # Normalize inputs
    unit_lower = unit.lower().strip()
    token_name = token.upper().strip()
    
    # Validate amount
    if isinstance(amount, (int, float)) and amount < 0:
        raise ValueError("Amount cannot be negative")
    
    # Convert amount to Decimal for precision
    if not isinstance(amount, Decimal):
        amount = Decimal(str(amount))
    
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    
    # Convert input to Wei (the base unit)
    if unit_lower == 'wei':
        wei_value = int(amount)
    elif unit_lower == 'gwei':
        wei_value = int(amount * WEI_PER_GWEI)
    elif unit_lower in ('token', 'eth', 'bnb', 'matic', 'avax', 'ftm', 'base'):
        # Support common EVM token names and generic 'token'
        wei_value = int(amount * WEI_PER_TOKEN)
    else:
        raise ValueError(
            f"Invalid unit '{unit}'. Supported units: 'wei', 'gwei', 'token', "
            f"'eth', 'bnb', or other EVM token names"
        )
    
    # Convert Wei to all formats
    gwei_value = Decimal(wei_value) / Decimal(WEI_PER_GWEI)
    token_value = Decimal(wei_value) / Decimal(WEI_PER_TOKEN)
    
    return {
        'wei': wei_value,
        'gwei': gwei_value,
        'token': token_value,
        'token_name': token_name
    }


if __name__ == '__main__':
    print("EVM Chain Value Converter - Examples\n")
    print("=" * 60)
    
    # Example 1: Convert 1 ETH to all formats
    print("\n1. Convert 1 ETH to all formats:")
    result = convert_evm_units(1, 'eth', token='ETH')
    print(f"   Wei:   {result['wei']}")
    print(f"   Gwei:  {result['gwei']}")
    print(f"   Token: {result['token']} {result['token_name']}")
    
    # Example 2: Convert 1 BNB to all formats
    print("\n2. Convert 1 BNB to all formats:")
    result = convert_evm_units(1, 'bnb', token='BNB')
    print(f"   Wei:   {result['wei']}")
    print(f"   Gwei:  {result['gwei']}")
    print(f"   Token: {result['token']} {result['token_name']}")
    
    # Example 3: Convert 20 Gwei to all formats (ETH)
    print("\n3. Convert 20 Gwei to all formats (ETH):")
    result = convert_evm_units(20, 'gwei', token='ETH')
    print(f"   Wei:   {result['wei']}")
    print(f"   Gwei:  {result['gwei']}")
    print(f"   Token: {result['token']} {result['token_name']}")
    
    # Example 4: Convert 1500000000000000000 Wei to all formats (BNB)
    print("\n4. Convert 1,500,000,000,000,000,000 Wei to all formats (BNB):")
    result = convert_evm_units(1500000000000000000, 'wei', token='BNB')
    print(f"   Wei:   {result['wei']}")
    print(f"   Gwei:  {result['gwei']}")
    print(f"   Token: {result['token']} {result['token_name']}")
    
    # Example 5: High precision conversion
    print("\n5. High precision: 0.000000005 ETH to all formats:")
    result = convert_evm_units(Decimal('0.000000005'), 'eth', token='ETH')
    print(f"   Wei:   {result['wei']}")
    print(f"   Gwei:  {result['gwei']}")
    print(f"   Token: {result['token']} {result['token_name']}")
    
    # Example 6: Typical gas price scenario
    print("\n6. Typical gas price: 50 Gwei (ETH):")
    result = convert_evm_units(50, 'gwei', token='ETH')
    print(f"   Wei:   {result['wei']}")
    print(f"   Gwei:  {result['gwei']}")
    print(f"   Token: {result['token']} {result['token_name']}")
    
    print("\n" + "=" * 60)
    print("Conversion complete!")

