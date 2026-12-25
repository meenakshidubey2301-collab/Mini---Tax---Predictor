# tax predictor 
education_tax = 2
cess_tax = 0.3
citizenship = input("Are you a Citizen of India ? ")
if citizenship.lower() == "yes":
    print("Welcome :)")

#-------------------Whole_Tax Calculatin--------------------------------------

    salary = int(input("Enter you Salary : "))
    if  salary <= 500000:
     tax_amount1 = 0 
     tax_amount2 = 0 
     tax_amount3 = 0 
     tax_amount4 = 0 
     tax_amount5 = 0 

    elif salary <= 700000:
          tax_amount1 = 0
          amount = salary - 500000
          tax_amount2 = amount*10/100
          tax_amount3 = 0 
          tax_amount4 = 0 
          tax_amount5 = 0 

    elif salary <= 1000000 :
         tax_amount1 = 0
         amount2 =  200000 
         tax_amount2 = amount2*10/100
         amount3 = salary - 700000
         tax_amount3 = amount3*15/100
         tax_amount4 = 0 
         tax_amount5 = 0 

    elif salary <= 1500000 :
             tax_amount1 = 0
             amount2 = 200000 
             tax_amount2 = amount2*10/100
             amount3 = 300000
             tax_amount3 = amount3*15/100
             amount4 = salary - 1000000
             tax_amount4 = amount4*20/100
             tax_amount5 = 0 
    elif salary <= 2000000:
         tax_amount1 = 0 
         amount2 = 200000
         tax_amount2 = amount2*10/100
         amount3 = 300000
         tax_amount3 = amount3*15/100
         amount4 = 500000
         tax_amount4 = amount4*20/100
         amount5 = salary - 1500000
         tax_amount5 = amount5*25/100 
    else:
         tax_amount1 = 0 
         tax_amount2 = 0 
         tax_amount3 = 0 
         tax_amount4 = 0 
         tax_amount5 = 0 
         amount6 = salary - 500000
         tax_amount6 = amount6 * 30 / 100

# ------------------Basic_Tax Calculation-----------------------------------

    if salary <= 2000000:
         basic_tax = tax_amount1 + tax_amount2 + tax_amount3 + tax_amount4 + tax_amount5 
    else :
         basic_tax = tax_amount6 

#----------------Additional_Tax Calculation----------------------------------

    education_tax = basic_tax * education_tax/100
    cess_tax = basic_tax*cess_tax/100
    final_tax = basic_tax + education_tax + cess_tax

#-------------------Display Result-------------------------------------------

    print("\n----------INCOME TAX REPORT----------")
    print("Annual Salary : " , salary)
    print("Exempted Amount : 500000")
    print("Taxable Amount : " , salary - 500000)

    print("\n---------TAX FOR EACH SLAB---------")
    print(" 0%  Tax : " , tax_amount1)
    print("10% Tax : " , tax_amount2)
    print("15% Tax : " , tax_amount3)
    print("20% Tax : " , tax_amount4)
    print("25% Tax : " , tax_amount5)
    if salary > 2000000:
            print("30% Tax : " , tax_amount6)

    print("\n-----------Additional_Tax Amount-------------")
    print("Educational Tax(2%): " , education_tax)
    print("Cess Tax(0.3%) : " , cess_tax)
    print("Final Total tax Payble :  " , final_tax)
else :
     print("This Calculator is designed for Indian Citizen")