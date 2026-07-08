def calculate_risk(status, behaviour, mac):

    score = 0

    if status == "Authorized":
        score = 0

    elif status == "Unknown":
        score = 30

    elif status == "Rogue":
        score = 60

    if behaviour == "Suspicious":
        score += 30

    if score > 100:
        score = 100

    if score <= 20:
        level = "Low"

    elif score <= 50:
        level = "Medium"

    elif score <= 80:
        level = "High"

    else:
        level = "Critical"

    return score, level