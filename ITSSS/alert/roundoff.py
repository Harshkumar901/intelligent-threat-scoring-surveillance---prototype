from decimal import Decimal
a = 0.1
b = 0.2
c = 0.3
Approximate_value = (a + b) - c
exact_value = (Decimal('0.1') + Decimal('0.2')) - Decimal('0.3')
roundoff_error = Decimal(Approximate_value) - exact_value
print("Approximate  value =", Approximate_value)
print("Exact value =", exact_value)
print("Round-off Error =", roundoff_error)