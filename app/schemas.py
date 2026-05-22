from pydantic import BaseModel

class ClaimCreate(BaseModel):
    customer_name: str
    description: str

class ClaimResponse(BaseModel):
    id: int
    customer_name: str
    description: str
    claim_type: str
    status: str