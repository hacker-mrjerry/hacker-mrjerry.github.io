# Program 44: Voting eligibility with exception handling
try:
    age = int(input("Enter age: "))
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age < 18:
        raise ValueError("Not eligible to vote (must be 18 or more)")
    print("Eligible to vote")
except ValueError as e:
    print("Error:", e)
