from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

print("E1:----------> ")
print("the output of 7/2 :" , 7/2)
print("The Output of 7//2 :" , 7//2)
print("The Output of -7//2 :" , -7//2)
print("The Output of 7%3 :", 7%3)
print("the output of divmod(17, 5) =", divmod(17, 5))
print("the output of 2 ** 100 =", 2 ** 100)  


print("E2:--------->")
def split_bill():
    totalbill = 100
    share = totalbill / 3
    share = round(share, 2)
    missing_paisa = totalbill - (share * 3)
    print(f"\nEach gets Rs {share}, Missing: Rs {missing_paisa}")

print("E3:--------->")

bill = 1000
after_tax = bill * 1.16
final_total = after_tax * 1.10
print(f"\nAfter 16% tax + 10% tip: Rs {final_total:.2f}")

print("E4:--------->")
print('\nDecimal(0.1)   =', Decimal(0.1))
print('Decimal("0.1") =', Decimal("0.1"))