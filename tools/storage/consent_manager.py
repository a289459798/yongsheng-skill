def is_authorized(consent_status: str) -> bool:
    return consent_status in {
        "self_authorized",
        "posthumous_authorized",
        "family_authorized",
        "organization_authorized",
    }
