def validate_claim(claim):

    if len(claim.description) < 10:
        return False

    return True