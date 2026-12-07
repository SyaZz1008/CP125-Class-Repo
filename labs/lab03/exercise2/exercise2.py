# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations, station_name):
    for i in range(len(stations)):
        if stations[i] == station_name:
            return i
    
    return -1

def count_stops(stations, start_station, end_station):
    start_index = find_station(stations, start_station)
    end_index = find_station(stations, end_station)

    if start_station == -1 or end_station == -1:
        return -1
    
    return end_index - start_index

stations = ["Central", "Marina", "Bukit", "Orchard", "Sentosa"]
subway_line = count_stops(stations,"Marina", "Sentosa")
print(f"Total stops: {subway_line}")
