def update_brake_command(actual_speed, limit_speed):
    margin = 5  # km/h allowed above limit
    if actual_speed <= limit_speed:
        return "NO_BRAKE"
    elif actual_speed <= limit_speed + margin:
        return "SERVICE_BRAKE"
    else:
        return "EMERGENCY_BRAKE"


# simple test
if __name__ == "__main__":
    print(update_brake_command(140, 140))  # NO_BRAKE
    print(update_brake_command(143, 140))  # SERVICE_BRAKE
    print(update_brake_command(150, 140))  # EMERGENCY_BRAKE
