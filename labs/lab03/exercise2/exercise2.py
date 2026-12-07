# Lab 03 Exercise 2: Subway Station Hop Counter
stations = ["Central", "Marina", "Bukit","Orchard", "Sentosa"]

def find_station(stations_name, stations):
    for i in range (len(stations)):
        if stations[i] == stations_name:
            return i
    return -1
        
def count_stops(stations, start_station, stop_station):
    start_index = find_station(start_station, stations)
    stop_index = find_station(stop_station, stations)

    if start_index == -1 or stop_index ==-1:
        return -1
    
    
    
      

