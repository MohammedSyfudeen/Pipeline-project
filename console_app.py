
from core import calculate_emi

def main():
    print("EMI Calculator (Console Version)")
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    tenure = int(input("Enter tenure (months): "))
    emi = calculate_emi(principal, rate, tenure)
    print(f"\nYour EMI is: {emi:.2f}")

if __name__ == "__main__":
    main()
