#1. Parking Lot management
#Track Vehicle Entry/exit, available spots,and compute parking fees.
class ParkingLot:
    total_spots = 5
    available_spots = 5
    parking_fee_per_hour = 20
    vehicles = {}
    def vehicle_entry(self, vehicle_number, entry_hour):
        if ParkingLot.available_spots > 0:
            ParkingLot.vehicles[vehicle_number] = entry_hour
            ParkingLot.available_spots -= 1
            print("Vehicle Entered Successfully")
        else:
            print("Parking Full")
    def vehicle_exit(self, vehicle_number, exit_hour):
        if vehicle_number in ParkingLot.vehicles:
            entry_hour = ParkingLot.vehicles[vehicle_number]
            hours = exit_hour - entry_hour
            fee = hours * ParkingLot.parking_fee_per_hour
            print("Vehicle Exit Successfully")
            print("Parking Hours:", hours)
            print("Total Fee:", fee)
            del ParkingLot.vehicles[vehicle_number]
            ParkingLot.available_spots += 1
        else:
            print("Vehicle Not Found")
    def show_available_spots(self):
        print("Available Spots:", ParkingLot.available_spots)
p1 = ParkingLot()
p1.vehicle_entry("WB01A1234", 1)
p1.show_available_spots()
p1.vehicle_exit("WB01A1234", 4)
p1.show_available_spots()