# Smart Transport Management System

An Object-Oriented Python project demonstrating **all five types of inheritance** in Python through a vehicle rental management system.

## Features

- Add vehicles across 6 categories: `Car`, `ElectricCar`, `Bike`, `Bus`, `SmartVehicle`, and `SmartCar`
- View all registered vehicles and their type-specific details
- Calculate rental cost by vehicle and number of rental days

## Inheritance & OOP Concepts Used

1. **Single Inheritance:** `Vehicle` -> `Car`
2. **Multilevel Inheritance:** `Vehicle` -> `Car` -> `ElectricCar`
3. **Hierarchical Inheritance:** `Vehicle` -> `Bike`, `Vehicle` -> `Bus`
4. **Multiple Inheritance:** `Vehicle` + `GPS` -> `SmartVehicle`
5. **Hybrid Inheritance:** `Car` + `GPS` -> `SmartCar`
6. `super()` function, constructor inheritance, and method overriding

## How to Run

```bash
python smart_transport_management_system.py
```
