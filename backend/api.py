"""
FastAPI Backend for EVM Chain Value Converter

This API provides a RESTful endpoint for converting cryptocurrency values
between Wei, Gwei, and Token units for EVM-compatible blockchains.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
from decimal import Decimal


def convert_evm_units(
    amount: int | float | Decimal, 
    unit: str, 
    token: str = 'ETH'
) -> dict[str, int | Decimal | str]:
    """Convert EVM chain value between Wei, Gwei, and Token units."""
    WEI_PER_GWEI = 10 ** 9
    WEI_PER_TOKEN = 10 ** 18
    
    unit_lower = unit.lower().strip()
    token_name = token.upper().strip()
    
    if isinstance(amount, (int, float)) and amount < 0:
        raise ValueError("Amount cannot be negative")
    
    if not isinstance(amount, Decimal):
        amount = Decimal(str(amount))
    
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    
    if unit_lower == 'wei':
        wei_value = int(amount)
    elif unit_lower == 'gwei':
        wei_value = int(amount * WEI_PER_GWEI)
    elif unit_lower in ('token', 'eth', 'bnb', 'matic', 'avax', 'ftm', 'base'):
        wei_value = int(amount * WEI_PER_TOKEN)
    else:
        raise ValueError(
            f"Invalid unit '{unit}'. Supported units: 'wei', 'gwei', 'token', "
            f"'eth', 'bnb', or other EVM token names"
        )
    
    gwei_value = Decimal(wei_value) / Decimal(WEI_PER_GWEI)
    token_value = Decimal(wei_value) / Decimal(WEI_PER_TOKEN)
    
    return {
        'wei': wei_value,
        'gwei': gwei_value,
        'token': token_value,
        'token_name': token_name
    }

app = FastAPI(
    title="EVM Chain Value Converter API",
    description="Convert values between Wei, Gwei, and Token units for EVM chains",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ConversionRequest(BaseModel):
    """Request model for conversion endpoint"""
    amount: float | int | str = Field(
        ..., 
        description="The amount to convert",
        examples=[1, "1.5", 1000000000000000000]
    )
    unit: str = Field(
        ..., 
        description="Source unit (wei, gwei, token, eth, bnb, etc.)",
        examples=["eth", "gwei", "wei"]
    )
    token: str = Field(
        default="ETH",
        description="Token name for labeling (ETH, BNB, MATIC, etc.)",
        examples=["ETH", "BNB", "MATIC"]
    )

    @field_validator('amount')
    @classmethod
    def validate_amount(cls, v):
        """Validate that amount is non-negative"""
        try:
            amount = float(v) if isinstance(v, str) else v
            if amount < 0:
                raise ValueError("Amount must be non-negative")
            return v
        except (ValueError, TypeError) as e:
            raise ValueError(f"Invalid amount: {e}")


class ConversionResponse(BaseModel):
    """Response model for conversion endpoint"""
    wei: int = Field(..., description="Value in Wei (smallest unit)")
    gwei: str = Field(..., description="Value in Gwei")
    token: str = Field(..., description="Value in token units")
    token_name: str = Field(..., description="Token name (uppercase)")


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "EVM Chain Value Converter API",
        "version": "1.0.0",
        "endpoints": {
            "POST /convert": "Convert between Wei, Gwei, and Token units",
            "GET /health": "Health check endpoint"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.post("/convert", response_model=ConversionResponse)
async def convert(request: ConversionRequest):
    """
    Convert cryptocurrency values between different units.
    
    Supports conversion between:
    - Wei (smallest unit)
    - Gwei (10^9 Wei)
    - Token (10^18 Wei) - ETH, BNB, MATIC, etc.
    
    Works for any EVM-compatible blockchain as they all share the same unit structure.
    """
    try:
        # Convert string to Decimal if needed for precision
        amount = Decimal(str(request.amount)) if isinstance(request.amount, str) else request.amount
        
        result = convert_evm_units(
            amount=amount,
            unit=request.unit,
            token=request.token
        )
        
        # Convert Decimal to string for JSON serialization
        return {
            "wei": result["wei"],
            "gwei": str(result["gwei"]),
            "token": str(result["token"]),
            "token_name": result["token_name"]
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

