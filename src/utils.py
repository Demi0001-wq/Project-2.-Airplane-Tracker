from src.aeroplane import Aeroplane

def filter_aeroplanes(aeroplanes: list[Aeroplane], countries: list[str]) -> list[Aeroplane]:
    """Filters aeroplanes by country of registration."""
    if not countries:
        return aeroplanes
    return [plane for plane in aeroplanes if plane.origin_country in countries]

def get_aeroplanes_by_altitude(aeroplanes: list[Aeroplane], altitude_range: str) -> list[Aeroplane]:
    """Filters aeroplanes by altitude range (e.g., '1000 - 5000')."""
    try:
        if '-' in altitude_range:
            parts = altitude_range.split('-')
            low = float(parts[0].strip())
            high = float(parts[1].strip())
        else:
            low = float(altitude_range.strip())
            high = float('inf')
        
        return [plane for plane in aeroplanes if low <= plane.geo_altitude <= high]
    except (ValueError, IndexError):
        return aeroplanes

def sort_aeroplanes(aeroplanes: list[Aeroplane], reverse: bool = True) -> list[Aeroplane]:
    """Sorts aeroplanes by altitude by default."""
    return sorted(aeroplanes, reverse=reverse)

def get_top_aeroplanes(aeroplanes: list[Aeroplane], n: int) -> list[Aeroplane]:
    """Returns top N aeroplanes."""
    return aeroplanes[:n]

def print_aeroplanes(aeroplanes: list[Aeroplane]) -> None:
    """Prints aeroplane information in a human-readable format."""
    if not aeroplanes:
        print("No aeroplanes found.")
        return
        
    print(f"{'Callsign':<10} | {'Country':<20} | {'Altitude':<10} | {'Velocity':<10}")
    print("-" * 60)
    for plane in aeroplanes:
        print(f"{plane.callsign:<10} | {plane.origin_country:<20} | {plane.geo_altitude:<10.2f} | {plane.velocity:<10.2f}")
