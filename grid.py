def get_price(hour):

    if 0 <= hour < 6:
        return 2

    elif 6 <= hour < 12:
        return 5

    elif 12 <= hour < 17:
        return 8

    elif 17 <= hour < 21:
        return 15

    else:
        return 6