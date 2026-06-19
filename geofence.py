import math

STOPS = [
    {"id": 1, "name": "Art of Living", "lat": 12.8285405, "lon": 77.5125672},
    {"id": 2, "name": "DSU", "lat": 12.8250713, "lon": 77.5137870},
    {"id": 3, "name": "Udipalaya", "lat": 12.8203190, "lon": 77.5137065},
    {"id": 4, "name": "Brigade", "lat": 12.8131522, "lon": 77.5120489},
    {"id": 5, "name": "Kaggalipura", "lat": 12.8002448, "lon": 77.5084913},
]

RADIUS = 500

def haversine(lat1, lon1, lat2, lon2):
    R = 6371000
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)

    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return 2 * R * math.atan2(math.sqrt(a), math.sqrt(1-a))

def detect_stop(lat, lon):
    for stop in STOPS:
        if haversine(lat, lon, stop["lat"], stop["lon"]) <= RADIUS:
            return stop
    return None