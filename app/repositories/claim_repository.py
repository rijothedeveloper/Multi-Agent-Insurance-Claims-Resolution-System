from sqlalchemy import text
from app.models import Claim

def create_claim(db, customer_name, description, claim_type):

    claim = Claim(
        customer_name=customer_name,
        description=description,
        claim_type=claim_type,
        status="submitted"
    )

    db.add(claim)
    db.commit()
    db.refresh(claim)

    return claim

def get_claim_statistics(db):

    query = text("""
    SELECT claim_type, COUNT(*) as total
    FROM claims
    GROUP BY claim_type
    """)

    result = db.execute(query)

    return result.fetchall()