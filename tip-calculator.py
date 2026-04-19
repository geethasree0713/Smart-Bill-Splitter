import sys

def get_float_input(prompt):
    """Safely get a float input from user"""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("❌ Value cannot be negative. Try again.")
                continue
            return value
        except ValueError:
            print("❌ Invalid input. Please enter a number.")

def get_int_input(prompt):
    """Safely get an integer input from user"""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("❌ Must be greater than zero.")
                continue
            return value
        except ValueError:
            print("❌ Invalid input. Please enter an integer.")

def calculate_tip(bill, tip_percent):
    return bill * (tip_percent / 100)

def split_bill(total, people):
    return total / people

def display_summary(bill, tip_percent, people, tip_amount, total, per_person):
    print("\n" + "="*40)
    print("💰 BILL SUMMARY")
    print("="*40)
    print(f"Original Bill      : ${bill:.2f}")
    print(f"Tip Percentage     : {tip_percent}%")
    print(f"Tip Amount         : ${tip_amount:.2f}")
    print(f"Total Bill         : ${total:.2f}")
    print(f"People             : {people}")
    print(f"Each Person Pays   : ${per_person:.2f}")
    print("="*40 + "\n")

def main():
    print("🍽️  Welcome to Advanced Tip Calculator 🍽️")

    bill = get_float_input("Enter total bill amount: $")
    tip_percent = get_float_input("Enter tip percentage (e.g., 10, 12, 15): ")
    people = get_int_input("Number of people splitting the bill: ")

    tip_amount = calculate_tip(bill, tip_percent)
    total_bill = bill + tip_amount
    per_person = split_bill(total_bill, people)

    display_summary(bill, tip_percent, people, tip_amount, total_bill, per_person)

    # Optional restart feature
    again = input("🔁 Do you want to calculate again? (y/n): ").lower()
    if again == 'y':
        main()
    else:
        print("👋 Thank you for using the calculator!")
        sys.exit()

if __name__ == "__main__":
    main()