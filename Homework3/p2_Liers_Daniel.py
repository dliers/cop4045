"""Daniel Liers
Z23716566"""
class ParkingPermit:
    def __init__(self, owner: str, months: int,
                 fee_schedule: dict[str, int]) -> None:
        
        self.owner = owner
        self.months = months
        self.fee_schedule = fee_schedule

    def __str__(self) -> str:
        
        return f"Parking Permit - Owner: {self.owner}, Months: {self.months}"

    def __repr__(self) -> str:
        
        return f"ParkingPermit({self.owner!r}, {self.months!r}, {self.fee_schedule!r})"

class StudentPermit(ParkingPermit):    
    def __init__(self, owner: str, months: int,
                 fee_schedule: dict[str, int],
                 vehicles: int) -> None:
        
        super().__init__(owner, months, fee_schedule)

        self.vehicles = vehicles

    def cost(self) -> int:
        
        monthly_fee = self.fee_schedule["student_monthly"]
        extra_vehicle_fee = self.fee_schedule["extra_vehicle"]

        total = self.months * monthly_fee

        if self.vehicles > 1:
            total = total + (self.vehicles - 1) * extra_vehicle_fee

        return total

    def __str__(self) -> str:
        
        return f"Student Permit - Owner: {self.owner}, Months: {self.months}, Vehicles: {self.vehicles}, Cost: ${self.cost()}"

    def __repr__(self) -> str:
        
        return f"StudentPermit({self.owner!r}, {self.months!r}, {self.fee_schedule!r}, {self.vehicles!r})"

class FacultyPermit(ParkingPermit):
    def __init__(self, owner: str, months: int,
                 fee_schedule: dict[str, int],
                 garage_access: bool) -> None:
        
        super().__init__(owner, months, fee_schedule)

        self.garage_access = garage_access

    def cost(self) -> int:
        
        monthly_fee = self.fee_schedule["faculty_monthly"]
        garage_fee = self.fee_schedule["garage_monthly"]

        total = self.months * monthly_fee

        if self.garage_access:
            total = total + self.months * garage_fee

        return total

    def __str__(self) -> str:
        
        return f"Faculty Permit - Owner: {self.owner}, Months: {self.months}, Garage Access: {self.garage_access}, Cost: ${self.cost()}"

    def __repr__(self) -> str:
        
        return f"FacultyPermit({self.owner!r}, {self.months!r}, {self.fee_schedule!r}, {self.garage_access!r})"

def summarize_list(permits: list[ParkingPermit]) -> int:
    
    total_revenue = 0

    for permit in permits:
        print(str(permit))

        print(f"Owner: {permit.owner}, Cost: ${permit.cost()}")

        total_revenue = total_revenue + permit.cost()

    return total_revenue

def main() -> None:

    print("Daniel Liers Z23716566")

    
    fee_schedule = {
        "student_monthly": 25,
        "extra_vehicle": 10,
        "faculty_monthly": 40,
        "garage_monthly": 15
    }

    
    student1 = StudentPermit("John", 4, fee_schedule, 2)
    student2 = StudentPermit("Mike", 3, fee_schedule, 1)

    
    faculty1 = FacultyPermit("Sarah", 4, fee_schedule, True)
    faculty2 = FacultyPermit("David", 2, fee_schedule, False)

    
    print("Parking Permit Objects:")
    print(student1)
    print(student2)
    print(faculty1)
    print(faculty2)

    
    print("\nObject Representations:")
    print(repr(student1))
    print(repr(faculty1))

    
    permits = [student1, student2, faculty1, faculty2]

    
    print("\nPermit Summary:")
    total_revenue = summarize_list(permits)

    
    print("\nTotal Revenue: $", total_revenue)


if __name__ == "__main__":
    main()

