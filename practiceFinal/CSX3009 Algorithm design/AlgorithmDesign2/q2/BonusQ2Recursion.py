# Input
N = int(input())
Petrol = list(map(int, input().split()))
Distance = list(map(int, input().split()))


def Travel(petrol, distance):
    """
    Identify the starting gas station from where we can complete the journey through every gas station.
    """
    N = len(petrol)

    for i in range(N):
        fuel = 0
        j = i
        count = 0  # Counter to check if we have visited all stations

        while True:
            fuel += petrol[j] - distance[j]
            if fuel < 0:
                break  # Can't proceed further

            j = (j + 1) % N  # Move to the next station
            count += 1

            # If we have visited all stations and have positive fuel, return current starting station
            if count == N:
                return i

    return -1  # Return -1 if no such station exists.


# Output
starting_station = can_complete_circuit(Petrol, Distance)
print(starting_station)
