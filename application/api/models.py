from decimal import Decimal
from pydantic import BaseModel, Field


class TransferRequest(BaseModel):
    source_account: str = Field(
        min_length=6,
        max_length=20
    )

    destination_account: str = Field(
        min_length=6,
        max_length=20
    )

    amount: Decimal = Field(
        gt=0,
        max_digits=10,
        decimal_places=2
    )


class CustomerResponse(BaseModel):
    customer_id: str
    account_type: str
    status: str