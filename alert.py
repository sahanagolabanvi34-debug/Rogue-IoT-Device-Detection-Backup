def generate_alert(ip, risk_score, risk_level):

    if risk_level == "Critical":
        return f"🔴 CRITICAL ALERT: Device {ip} has Risk Score {risk_score}"

    elif risk_level == "High":
        return f"🟠 HIGH RISK ALERT: Device {ip} has Risk Score {risk_score}"

    elif risk_level == "Medium":
        return f"🟡 WARNING: Device {ip} has Risk Score {risk_score}"

    else:
        return "No Alert"