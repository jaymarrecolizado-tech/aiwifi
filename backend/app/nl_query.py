from typing import Dict, Optional


def parse_natural_language(query: str) -> Dict[str, Optional[str]]:
    """
    Very simple rule-based parser to extract status and province from queries like:
    "Show inactive sites in Cagayan" or "List active wifi in Manila".

    Returns a filters dict: {"status": str|None, "province": str|None}
    """
    q = (query or '').lower()
    status = None
    province = None

    # Status keywords
    if 'inactive' in q:
        status = 'inactive'
    elif 'active' in q:
        status = 'active'
    elif 'down' in q:
        status = 'down'
    elif 'up' in q:
        status = 'active'

    # Province extraction: look after 'in '
    if ' in ' in q:
        province = q.split(' in ', 1)[1].strip()
        # remove trailing punctuation
        province = province.rstrip('.,!')
    return {"status": status, "province": province}