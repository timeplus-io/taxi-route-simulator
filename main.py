from taxi_simulator import stream_taxi_data

# It yields dictionaries, not strings, so it's easy to use
for event in stream_taxi_data(num_cars=5, speed_kmh=80):
    print(f"Car {event['car_id']} is at {event['latitude']}, {event['longitude']}")
    
    # You can add logic here (e.g. send to API, write to DB)
    if event['speed_kmh'] > 100:
        print("Warning: Speeding!")