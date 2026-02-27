import pytest
from src.aeroplane import Aeroplane
from src.utils import filter_aeroplanes, get_aeroplanes_by_altitude, sort_aeroplanes

def test_filter_aeroplanes():
    p1 = Aeroplane("1", "C1", "Spain", 100, 1000)
    p2 = Aeroplane("2", "C2", "France", 100, 1000)
    p3 = Aeroplane("3", "C3", "Spain", 100, 1000)
    planes = [p1, p2, p3]
    
    filtered = filter_aeroplanes(planes, ["Spain"])
    assert len(filtered) == 2
    assert p1 in filtered
    assert p3 in filtered

def test_get_aeroplanes_by_altitude():
    p1 = Aeroplane("1", "C1", "S", 100, 1000)
    p2 = Aeroplane("2", "C2", "S", 100, 5000)
    p3 = Aeroplane("3", "C3", "S", 100, 10000)
    planes = [p1, p2, p3]
    
    ranged = get_aeroplanes_by_altitude(planes, "2000 - 6000")
    assert len(ranged) == 1
    assert ranged[0] == p2
    
    single = get_aeroplanes_by_altitude(planes, "5000")
    assert len(single) == 2 # 5000 and 10000 (if we assume 5000 is min)
    # Wait, my implementation of get_aeroplanes_by_altitude for single number:
    # low = float(altitude_range.strip()), high = float('inf')
    # So it's "above this altitude"
    assert p2 in single
    assert p3 in single

def test_sort_aeroplanes():
    p1 = Aeroplane("1", "C1", "S", 100, 1000)
    p2 = Aeroplane("2", "C2", "S", 100, 5000)
    planes = [p1, p2]
    
    sorted_planes = sort_aeroplanes(planes, reverse=True)
    assert sorted_planes[0] == p2
    
    sorted_planes_asc = sort_aeroplanes(planes, reverse=False)
    assert sorted_planes_asc[0] == p1
