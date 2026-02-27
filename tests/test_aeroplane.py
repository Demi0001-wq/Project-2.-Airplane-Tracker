import pytest
from src.aeroplane import Aeroplane

def test_aeroplane_init():
    plane = Aeroplane("icao123", "CALL123", "Spain", 250.5, 10000.0)
    assert plane.icao24 == "icao123"
    assert plane.callsign == "CALL123"
    assert plane.origin_country == "Spain"
    assert plane.velocity == 250.5
    assert plane.geo_altitude == 10000.0

def test_aeroplane_validation():
    # Test invalid altitude
    plane = Aeroplane("icao", "call", "country", "not_a_number", None)
    assert plane.velocity == 0.0
    assert plane.geo_altitude == 0.0
    
    # Test non-string callsign
    plane = Aeroplane("icao", 123, "country", 100, 100)
    assert plane.callsign == "123"

def test_aeroplane_comparison():
    plane1 = Aeroplane("1", "C1", "S", 100, 1000)
    plane2 = Aeroplane("2", "C2", "S", 100, 2000)
    
    assert plane1 < plane2
    assert plane2 > plane1
    assert plane1 <= plane2
    assert plane2 >= plane1
    assert not (plane1 > plane2)

def test_compare_speed():
    plane1 = Aeroplane("1", "C1", "S", 500, 1000)
    plane2 = Aeroplane("2", "C2", "S", 300, 1000)
    
    assert plane1.compare_speed(plane2) == 1
    assert plane2.compare_speed(plane1) == -1
    
    plane3 = Aeroplane("3", "C3", "S", 500, 1000)
    assert plane1.compare_speed(plane3) == 0

def test_to_dict():
    plane = Aeroplane("icao", "call", "country", 100.5, 200.5)
    d = plane.to_dict()
    assert d["icao24"] == "icao"
    assert d["velocity"] == 100.5

def test_cast_to_object_list():
    data = [
        {"icao24": "1", "callsign": "C1", "origin_country": "USA", "velocity": 100, "geo_altitude": 1000},
        {"icao24": "2", "callsign": "C2", "origin_country": "UK", "velocity": 200, "geo_altitude": 2000}
    ]
    planes = Aeroplane.cast_to_object_list(data)
    assert len(planes) == 2
    assert planes[0].icao24 == "1"
    assert planes[1].callsign == "C2"
