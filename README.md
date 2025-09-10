# Clunkers

A simple vehicle management system for tracking old cars and their condition.

## Description

Clunkers is a Python-based application that helps you manage and track a collection of old vehicles (clunkers). You can add vehicles with their make, model, year, and condition, list your collection, and remove vehicles as needed.

## Features

- Add vehicles to your collection with make, model, year, and condition
- List all vehicles in your collection
- Remove vehicles from your collection
- Persistent storage using JSON
- Simple command-line interface

## Usage

Run the application:

```bash
python3 clunkers.py
```

### Example Usage

```
Welcome to Clunkers - Vehicle Management System
=============================================

Options:
1. Add vehicle
2. List vehicles
3. Remove vehicle
4. Exit

Enter your choice (1-4): 1
Enter make: Ford
Enter model: Pinto
Enter year: 1975
Enter condition (optional): Rusty but runs

Added: 1975 Ford Pinto - Rusty but runs
```

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Data Storage

Vehicle data is stored in `clunkers.json` in the same directory as the script. This file is automatically created when you add your first vehicle.

## License

This project is open source and available under the MIT License.