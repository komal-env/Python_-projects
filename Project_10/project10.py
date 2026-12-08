

# SMART TRANSPORT MANAGEMENT SYSTEM
# Demonstration of Types of Inheritance in Python



# ==================================================
# 1. SINGLE INHERITANCE
# ==================================================

class Vehicle:

    def __init__(self, brand, model, rent_per_day):
        self.brand = brand
        self.model = model
        self.rent_per_day = rent_per_day

    def display_vehicle(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Rent Per Day: Rs.", self.rent_per_day)


class Car(Vehicle):

    def __init__(self, brand, model, rent_per_day, seats):
        super().__init__(brand, model, rent_per_day)
        self.seats = seats

    def display_vehicle(self):
        print("\n--- CAR DETAILS ---")
        super().display_vehicle()
        print("Number of Seats:", self.seats)


# ==================================================
# 2. MULTILEVEL INHERITANCE
# ==================================================

class ElectricCar(Car):

    def __init__(self, brand, model, rent_per_day, seats, battery):
        super().__init__(brand, model, rent_per_day, seats)
        self.battery = battery

    def display_vehicle(self):
        print("\n--- ELECTRIC CAR DETAILS ---")
        super().display_vehicle()
        print("Battery Capacity:", self.battery, "kWh")


# ==================================================
# 3. HIERARCHICAL INHERITANCE
# ==================================================

class Bike(Vehicle):

    def __init__(self, brand, model, rent_per_day, engine):
        super().__init__(brand, model, rent_per_day)
        self.engine = engine

    def display_vehicle(self):
        print("\n--- BIKE DETAILS ---")
        super().display_vehicle()
        print("Engine Capacity:", self.engine, "CC")


class Bus(Vehicle):

    def __init__(self, brand, model, rent_per_day, capacity):
        super().__init__(brand, model, rent_per_day)
        self.capacity = capacity

    def display_vehicle(self):
        print("\n--- BUS DETAILS ---")
        super().display_vehicle()
        print("Passenger Capacity:", self.capacity)


# ==================================================
# 4. MULTIPLE INHERITANCE
# ==================================================

class GPS:

    def __init__(self, gps_type):
        self.gps_type = gps_type

    def display_gps(self):
        print("GPS Type:", self.gps_type)


class SmartVehicle(Vehicle, GPS):

    def __init__(self, brand, model, rent_per_day, gps_type):
        Vehicle.__init__(self, brand, model, rent_per_day)
        GPS.__init__(self, gps_type)

    def display_vehicle(self):
        print("\n--- SMART VEHICLE DETAILS ---")
        super().display_vehicle()
        self.display_gps()


# ==================================================
# 5. HYBRID INHERITANCE
# ==================================================

class SmartCar(Car, GPS):

    def __init__(self, brand, model, rent_per_day, seats, gps_type):
        Car.__init__(self, brand, model, rent_per_day, seats)
        GPS.__init__(self, gps_type)

    def display_vehicle(self):
        print("\n--- HYBRID SMART CAR DETAILS ---")
        Car.display_vehicle(self)
        self.display_gps()


# ==================================================
# VEHICLE RENTAL MANAGEMENT
# ==================================================

class TransportManagement:

    def __init__(self):
        self.vehicles = []

    def add_vehicle(self):

        print("\n1. Car")
        print("2. Electric Car")
        print("3. Bike")
        print("4. Bus")
        print("5. Smart Vehicle")
        print("6. Smart Car")

        choice = input("\nSelect vehicle type: ")

        brand = input("Enter brand: ")
        model = input("Enter model: ")
        rent = float(input("Enter rent per day: "))

        if choice == "1":

            seats = int(input("Enter number of seats: "))
            vehicle = Car(brand, model, rent, seats)

        elif choice == "2":

            seats = int(input("Enter number of seats: "))
            battery = int(input("Enter battery capacity: "))

            vehicle = ElectricCar(
                brand, model, rent, seats, battery
            )

        elif choice == "3":

            engine = int(input("Enter engine capacity: "))
            vehicle = Bike(brand, model, rent, engine)

        elif choice == "4":

            capacity = int(input("Enter passenger capacity: "))
            vehicle = Bus(brand, model, rent, capacity)

        elif choice == "5":

            gps = input("Enter GPS type: ")
            vehicle = SmartVehicle(brand, model, rent, gps)

        elif choice == "6":

            seats = int(input("Enter number of seats: "))
            gps = input("Enter GPS type: ")

            vehicle = SmartCar(
                brand, model, rent, seats, gps
            )

        else:
            print("Invalid vehicle type!")
            return

        self.vehicles.append(vehicle)
        print("\nVehicle added successfully!")

    def view_vehicles(self):

        if not self.vehicles:
            print("\nNo vehicles available!")
            return

        for vehicle in self.vehicles:
            vehicle.display_vehicle()
            print("-----------------------------")

    def calculate_rent(self):

        if not self.vehicles:
            print("\nNo vehicles available!")
            return

        self.view_vehicles()

        try:
            index = int(input("\nEnter vehicle number (starting from 1): "))

            if index < 1 or index > len(self.vehicles):
                print("Invalid vehicle number!")
                return

            days = int(input("Enter number of rental days: "))

            if days <= 0:
                print("Days must be greater than zero!")
                return

            vehicle = self.vehicles[index - 1]
            total = vehicle.rent_per_day * days

            print("\nVehicle:", vehicle.brand, vehicle.model)
            print("Rental Days:", days)
            print("Total Rent: Rs.", total)

        except ValueError:
            print("Please enter a valid number!")


# ==================================================
# MAIN PROGRAM
# ==================================================

def main():

    system = TransportManagement()

    while True:

        print("\n========================================")
        print("       SMART TRANSPORT MANAGEMENT")
        print("========================================")

        print("1. Add Vehicle")
        print("2. View All Vehicles")
        print("3. Calculate Rental Cost")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            system.add_vehicle()

        elif choice == "2":
            system.view_vehicles()

        elif choice == "3":
            system.calculate_rent()

        elif choice == "4":
            print("\nThank you for using the system!")
            break

        else:
            print("\nInvalid choice! Try again.")


if __name__ == "__main__":
    main()
