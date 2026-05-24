from pydantic import BaseModel


class TransactionInput(BaseModel):

    time: float
    amount: float

    v1: float
    v2: float
    v3: float
    v4: float
    v5: float