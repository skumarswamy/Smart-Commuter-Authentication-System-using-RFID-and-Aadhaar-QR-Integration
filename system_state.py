passenger_count = 0

def update_count(action):
    global passenger_count

    if action == "IN":
        passenger_count += 1
    elif action == "OUT":
        passenger_count = max(0, passenger_count - 1)

    return passenger_count


def get_density():
    if passenger_count < 10:
        return "Low"
    elif passenger_count < 25:
        return "Medium"
    else:
        return "High"