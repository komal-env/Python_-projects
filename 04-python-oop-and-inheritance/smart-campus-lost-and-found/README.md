# Smart Campus Lost & Found Management System

An Object-Oriented Python console application designed to help students and staff report, search, claim, and track lost and found items on a college campus.

## Features

- Report **Lost** or **Found** items with unique ID validation
- View items filtered by status (`Lost`, `Found`, `Returned`)
- Search items by Item ID or partial name
- Claim found items with ownership verification (updates status to `Returned`)
- Delete item records and persist changes in `lost_found.txt`
- View campus-wide report statistics and update the campus name

## OOP Concepts Implemented

- Classes (`Item`, `LostFoundManager`) and objects
- Constructors (`__init__`) and `self`
- Instance variables and instance methods
- Class variables (`campus_name`, `total_reports`) and `@classmethod`
- `@staticmethod` (`validate_item`)
- Persistent text file storage (`lost_found.txt`)

## How to Run

```bash
python smart_campus_lost_and_found.py
```
