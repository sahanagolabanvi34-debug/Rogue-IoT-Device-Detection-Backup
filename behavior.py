from datetime import datetime

device_logs = {}

def monitor(ip):

    current_time = datetime.now()

    if ip not in device_logs:
        device_logs[ip] = []

    device_logs[ip].append(current_time)

    recent_times = []

    for t in device_logs[ip]:

        difference = (current_time - t).seconds

        if difference <= 10:
            recent_times.append(t)

    device_logs[ip] = recent_times

    if len(recent_times) >= 5:
        return "Suspicious"

    return "Normal"
    