
def hotel_info_node(state):

    hotel_context = """
    HOTEL NAME: Grand Palace Resort

    ABOUT:
    Grand Palace Resort is a sample luxury hotel.

    ROOM TYPES:
    Standard Room: Rs. 3,000 per night.
    Deluxe Room: Rs. 5,000 per night.
    Suite Room: Rs. 8,000 per night.

    FACILITIES:
    - Swimming pool
    - Free Wi-Fi
    - Restaurant
    - Room service
    - Fitness centre
    - Parking

    RESTAURANT:
    The resort has an in-house restaurant.
    Breakfast, lunch and dinner are available.

    CHECK-IN:
    2:00 PM

    CHECK-OUT:
    11:00 AM

    BOOKING:
    Guests can request a room reservation.
    Collect their name, check-in date, check-out date,
    number of guests and preferred room type.

    IMPORTANT:
    All hotel details and prices are sample information.
    Do not claim that a room is actually available.
    Do not claim that a booking is confirmed.
    """

    return {
        "hotel_context": hotel_context
    }
