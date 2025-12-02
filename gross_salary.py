basic_salary=int(input("Enter basic salary="))
if basic_salary>=20000:
    TA=0.25*basic_salary
    DA=0.20*basic_salary
else:
    TA=0.20*basic_salary
    DA=0.15*basic_salary

Gross_salary=basic_salary+TA+DA
print()
print("Gross salary=",Gross_salary)