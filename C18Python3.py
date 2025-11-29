def hotelCosts(nights):
    return 140*nights
def FlightCosts(city):
    if "Dubai" == city:
        return 300
    elif "Islamabad" == city:
        return 150
    elif "London" == city:
        return 400
    elif "NewYork" == city:
        return 500
    elif "Beijing"==city:
        return 200
def RentACarCosts(days):
    return 40*days
def TripCosts(nights, city, days):
    return hotelCosts(nights) + FlightCosts(city) + RentACarCosts(days)
print("The total amount doe the trip is", TripCosts(7, "Dubai", 7))