#!/usr/bin/env python3
"""
Clunkers - A simple vehicle management system for old cars
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class Vehicle:
    """Represents a clunker vehicle"""
    
    def __init__(self, make: str, model: str, year: int, condition: str = "Unknown"):
        self.make = make
        self.model = model
        self.year = year
        self.condition = condition
        self.added_date = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """Convert vehicle to dictionary for serialization"""
        return {
            'make': self.make,
            'model': self.model,
            'year': self.year,
            'condition': self.condition,
            'added_date': self.added_date
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Vehicle':
        """Create vehicle from dictionary"""
        vehicle = cls(data['make'], data['model'], data['year'], data['condition'])
        vehicle.added_date = data.get('added_date', datetime.now().isoformat())
        return vehicle
    
    def __str__(self) -> str:
        return f"{self.year} {self.make} {self.model} - {self.condition}"


class ClunkersManager:
    """Manages a collection of clunker vehicles"""
    
    def __init__(self, data_file: str = "clunkers.json"):
        self.data_file = data_file
        self.vehicles: List[Vehicle] = []
        self.load_vehicles()
    
    def add_vehicle(self, make: str, model: str, year: int, condition: str = "Unknown") -> None:
        """Add a new vehicle to the collection"""
        vehicle = Vehicle(make, model, year, condition)
        self.vehicles.append(vehicle)
        self.save_vehicles()
        print(f"Added: {vehicle}")
    
    def list_vehicles(self) -> None:
        """List all vehicles in the collection"""
        if not self.vehicles:
            print("No clunkers in the collection yet!")
            return
        
        print(f"\nClunkers Collection ({len(self.vehicles)} vehicles):")
        print("-" * 50)
        for i, vehicle in enumerate(self.vehicles, 1):
            print(f"{i}. {vehicle}")
    
    def remove_vehicle(self, index: int) -> None:
        """Remove a vehicle by index"""
        if 0 <= index < len(self.vehicles):
            removed = self.vehicles.pop(index)
            self.save_vehicles()
            print(f"Removed: {removed}")
        else:
            print("Invalid vehicle index!")
    
    def save_vehicles(self) -> None:
        """Save vehicles to JSON file"""
        data = [vehicle.to_dict() for vehicle in self.vehicles]
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_vehicles(self) -> None:
        """Load vehicles from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.vehicles = [Vehicle.from_dict(vehicle_data) for vehicle_data in data]
            except (json.JSONDecodeError, KeyError):
                print(f"Warning: Could not load data from {self.data_file}")
                self.vehicles = []


def main():
    """Main CLI interface for the Clunkers management system"""
    manager = ClunkersManager()
    
    print("Welcome to Clunkers - Vehicle Management System")
    print("=" * 45)
    
    while True:
        print("\nOptions:")
        print("1. Add vehicle")
        print("2. List vehicles")
        print("3. Remove vehicle")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            make = input("Enter make: ").strip()
            model = input("Enter model: ").strip()
            try:
                year = int(input("Enter year: ").strip())
            except ValueError:
                print("Invalid year! Please enter a number.")
                continue
            condition = input("Enter condition (optional): ").strip() or "Unknown"
            manager.add_vehicle(make, model, year, condition)
        
        elif choice == '2':
            manager.list_vehicles()
        
        elif choice == '3':
            manager.list_vehicles()
            try:
                index = int(input("Enter vehicle number to remove: ").strip()) - 1
                manager.remove_vehicle(index)
            except ValueError:
                print("Invalid input! Please enter a number.")
        
        elif choice == '4':
            print("Thanks for using Clunkers!")
            break
        
        else:
            print("Invalid choice! Please enter 1-4.")


if __name__ == "__main__":
    main()