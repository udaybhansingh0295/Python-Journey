# convert minutes to seconds

def convert_to_seconds(minutes):
    return minutes * 60

duration = int(input("Enter the duration in minutes: "))
result = convert_to_seconds(duration)
print("Total Seconds: ", result)