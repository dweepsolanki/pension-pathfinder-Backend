def generate_snapshot_message(category: str, confidence: float):
    if category == "struggle":
        if confidence < 40:
            return "Your future self may struggle financially. Small consistent changes today can completely change this trajectory."
        else:
            return "You are trying, but your current path may still lead to financial stress in retirement."

    elif category == "basic":
        if confidence < 50:
            return "You are building stability, but your retirement lifestyle may remain limited."
        else:
            return "You are on a stable path. With a few smarter financial moves, you can unlock a more comfortable future."

    elif category == "comfortable":
        if confidence < 70:
            return "You are progressing well. Your future self may enjoy stability but not full freedom."
        else:
            return "Your current discipline is building a financially secure and peaceful retirement life."

    elif category == "luxury":
        if confidence < 80:
            return "You are on track for financial independence. Strategic consistency will ensure long-term wealth freedom."
        else:
            return "Your future self is likely to enjoy financial freedom, flexibility, and aspirational living."

    return "Your retirement journey is evolving."


def generate_snapshot(future_life: str, corpus: float, confidence: float):

    if future_life == "luxury":
        return {
            "snapshot_image": "rich",
            "snapshot_message": generate_snapshot_message("luxury", confidence),
            "lifestyle_score": 95
        }

    elif future_life == "comfortable":
        return {
            "snapshot_image": "comfortable",
            "snapshot_message": generate_snapshot_message("comfortable", confidence),
            "lifestyle_score": 75
        }

    elif future_life == "basic":
        return {
            "snapshot_image": "basic",
            "snapshot_message": generate_snapshot_message("basic", confidence),
            "lifestyle_score": 55
        }

    else:
        return {
            "snapshot_image": "poor",
            "snapshot_message": generate_snapshot_message("struggle", confidence),
            "lifestyle_score": 35
        }