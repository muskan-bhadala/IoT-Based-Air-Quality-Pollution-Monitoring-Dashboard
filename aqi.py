
def pm25_aqi(pm25: float) -> int:
    """
    Simplified PM2.5 AQI interpolation.
    This calculation is indicative only.
    """

    c = max(0.0, min(500.0, float(pm25)))
    c = int(c * 10) / 10

    bands = [
        (0.0, 12.0, 0, 50),
        (12.1, 35.4, 51, 100),
        (35.5, 55.4, 101, 150),
        (55.5, 150.4, 151, 200),
        (150.5, 250.4, 201, 300),
        (250.5, 350.4, 301, 400),
        (350.5, 500.4, 401, 500),
    ]

    for clo, chi, ilo, ihi in bands:
        if clo <= c <= chi:
            aqi = ((ihi - ilo) * (c - clo)) / (chi - clo) + ilo
            return round(aqi)

    return 500


def category(aqi: int) -> str:
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"
