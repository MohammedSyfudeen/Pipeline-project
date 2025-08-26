# core.py
# Shared logic for EMI calculation

def calculate_emi(principal, rate, tenure):
    """
    Calculate the Equated Monthly Installment (EMI).
    :param principal: Loan amount
    :param rate: Annual interest rate (in percent)
    :param tenure: Tenure in months
    :return: EMI amount
    """
    monthly_rate = rate / (12 * 100)
    emi = (principal * monthly_rate * (1 + monthly_rate) ** tenure) / ((1 + monthly_rate) ** tenure - 1)
    return emi
