
import random
from datetime import datetime


def read_simulated_sensors():
    """
    Generate realistic-looking demonstration data.
    These are simulated values, not real measurements.
    """

    data = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "pm25": round(max(0, random.gauss(32, 15)), 1),
        "pm10": round(max(0, random.gauss(58, 22)), 1),
        "temp": round(random.uniform(21, 36), 1),
        "hum": round(random.uniform(25, 75), 1),
        "gas": random.randint(120, 650),
    }

    return data
