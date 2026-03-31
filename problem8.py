#Unpack a Sensor Reading Tuple ⭐⭐
def describe_sensor(items):
    name, reading, unit = items
    answer = f"{name}: {reading}{unit}"
    return answer


print(describe_sensor(("Temperature", 36.6, "°C")))

print(describe_sensor(("Wind speed", 72, "km/h")))