import os
import json
import pytest
from src.json_saver import JSONSaver
from src.aeroplane import Aeroplane

@pytest.fixture
def temp_json_file(tmp_path):
    f = tmp_path / "test_planes.json"
    return str(f)

def test_json_saver_init(temp_json_file):
    saver = JSONSaver(temp_json_file)
    assert os.path.exists(temp_json_file)
    # Check if initialized as empty list
    with open(temp_json_file, 'r') as f:
        assert json.load(f) == []

def test_add_aeroplane(temp_json_file):
    saver = JSONSaver(temp_json_file)
    plane = Aeroplane("icao1", "C1", "Spain", 100, 1000)
    saver.add_aeroplane(plane)
    
    with open(temp_json_file, 'r') as f:
        data = json.load(f)
        assert len(data) == 1
        assert data[0]["icao24"] == "icao1"

def test_add_duplicate(temp_json_file):
    saver = JSONSaver(temp_json_file)
    plane = Aeroplane("icao1", "C1", "Spain", 100, 1000)
    saver.add_aeroplane(plane)
    saver.add_aeroplane(plane) # Duplicate
    
    with open(temp_json_file, 'r') as f:
        data = json.load(f)
        assert len(data) == 1

def test_delete_aeroplane(temp_json_file):
    saver = JSONSaver(temp_json_file)
    plane = Aeroplane("icao1", "C1", "Spain", 100, 1000)
    saver.add_aeroplane(plane)
    saver.delete_aeroplane(plane)
    
    with open(temp_json_file, 'r') as f:
        data = json.load(f)
        assert len(data) == 0

def test_get_aeroplanes(temp_json_file):
    saver = JSONSaver(temp_json_file)
    plane = Aeroplane("icao1", "C1", "Spain", 100, 1000)
    saver.add_aeroplane(plane)
    
    result = saver.get_aeroplanes({"origin_country": "Spain"})
    assert len(result) == 1
    
    result_none = saver.get_aeroplanes({"origin_country": "France"})
    assert len(result_none) == 0
