#!/usr/bin/env python3
"""
Simple test script for the Clunkers application
"""

import os
import tempfile
import json
from clunkers import Vehicle, ClunkersManager


def test_vehicle_creation():
    """Test creating a Vehicle object"""
    vehicle = Vehicle("Ford", "Pinto", 1975, "Rusty")
    assert vehicle.make == "Ford"
    assert vehicle.model == "Pinto"
    assert vehicle.year == 1975
    assert vehicle.condition == "Rusty"
    print("✓ Vehicle creation test passed")


def test_vehicle_serialization():
    """Test Vehicle to/from dict conversion"""
    vehicle = Vehicle("Chevrolet", "Chevette", 1978, "Fair")
    vehicle_dict = vehicle.to_dict()
    
    # Test serialization
    assert vehicle_dict["make"] == "Chevrolet"
    assert vehicle_dict["model"] == "Chevette"
    assert vehicle_dict["year"] == 1978
    assert vehicle_dict["condition"] == "Fair"
    
    # Test deserialization
    new_vehicle = Vehicle.from_dict(vehicle_dict)
    assert new_vehicle.make == vehicle.make
    assert new_vehicle.model == vehicle.model
    assert new_vehicle.year == vehicle.year
    assert new_vehicle.condition == vehicle.condition
    print("✓ Vehicle serialization test passed")


def test_manager_functionality():
    """Test ClunkersManager functionality"""
    # Use a temporary file for testing
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as tmp_file:
        test_file = tmp_file.name
    
    try:
        # Test manager creation and adding vehicles
        manager = ClunkersManager(test_file)
        assert len(manager.vehicles) == 0
        
        # Add vehicles
        manager.add_vehicle("Ford", "Pinto", 1975, "Rusty")
        manager.add_vehicle("Dodge", "Dart", 1974, "Fair")
        assert len(manager.vehicles) == 2
        
        # Test persistence - create new manager with same file
        manager2 = ClunkersManager(test_file)
        assert len(manager2.vehicles) == 2
        assert manager2.vehicles[0].make == "Ford"
        assert manager2.vehicles[1].make == "Dodge"
        
        # Test removal
        manager2.remove_vehicle(0)
        assert len(manager2.vehicles) == 1
        assert manager2.vehicles[0].make == "Dodge"
        
        print("✓ Manager functionality test passed")
        
    finally:
        # Clean up test file
        if os.path.exists(test_file):
            os.unlink(test_file)


def main():
    """Run all tests"""
    print("Running Clunkers tests...")
    print("-" * 30)
    
    test_vehicle_creation()
    test_vehicle_serialization()
    test_manager_functionality()
    
    print("-" * 30)
    print("All tests passed! ✓")


if __name__ == "__main__":
    main()