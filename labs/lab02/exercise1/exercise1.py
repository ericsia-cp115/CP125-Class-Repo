# Lab 02 Exercise 1: Mall Parking

import math

def time_to_minutes(hour, minute):
    minutes = (hour*60) + minute
    return minutes

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
    return fee

def print_ticket(plate,minutes_parked, fee):
    print(f"{plate}:{minutes_parked} min, RM{fee:.2f}")

entry_minutes1 = time_to_minutes(8,50)
exit_minutes1 = time_to_minutes(9,2)
minutes_parked1 = exit_minutes1 - entry_minutes1
fee1 = calculate_parking_fee(minutes_parked1)
print_ticket("WXY 1234", minutes_parked1, fee1)

entry_minutes2 = time_to_minutes(10,0)
exit_minutes2 = time_to_minutes(12,30)
minutes_parked2 = exit_minutes2 - entry_minutes2
fee2 = calculate_parking_fee(minutes_parked2)
print_ticket("BKT 88", minutes_parked2, fee2)

entry_minutes3 = time_to_minutes(9,15)
exit_minutes3 = time_to_minutes(20,40)
minutes_parked3 = exit_minutes3 - entry_minutes3
fee3 = calculate_parking_fee(minutes_parked3)
print_ticket("SAB 7701", minutes_parked3, fee3)
