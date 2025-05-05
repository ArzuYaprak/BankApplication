import os

class Customer():
    def __init__(self,TC,Name,Password):
        self.tc = TC
        self.name = Name
        self.password = Password
        self.balance = 0
        
        
        
class Bank():
    def __init__(self):
        self.customers = list()
        
        
    def become_customer(self,TC,Name,Password):
        self.customers.append(Customer(TC,Name,Password))
        print("Thank you for registering for internet banking:)")
        
bank = Bank()  
menu = "Click enter to return to the main menu"
while True:
    
    os.system("cls")     
    print(""" 
          
          1)I'm Customer
          2)Become Customer
          3)Quit
          
          """)

    choise = input("Make a choise : ")
    if choise == "1":
        
        entered_tc = input("Enter your TC : ")
        tc_no = [a.tc for a in bank.customers]
        if entered_tc in tc_no:
            for customer in bank.customers:
                if entered_tc == customer.tc:
                    entered_password = input("Enter yor password : ")
                    if entered_password == customer.password:
                        while True:
                            os.system("cls")
                            
                            print("""
                                  
                                  Welcome {}
                                  
                                1)Balance Inquiry
                                2)Deposit Money
                                3)Transfer Money
                                4)Withdraw Money
                                Q)Exit
                                  
                                  """.format( customer.name ))
                            choise2 = input("Enter a number")
                            
                            if choise2 == "1":
                                print("Balance : {} ".format(customer.balance))
                                input(menu)
                            elif choise2 == "2":
                                deposited_amount = int(input("Balance : "))
                                approve = input("Do you approve of depositing ${} into your account? (Y/N) : ".format(deposited_amount))
                                if approve == "Y" or approve =="y":
                                    customer.balance += deposited_amount
                                    print("Deposited your money")
                                    input(menu)
                                elif approve == "N" or approve == "n":
                                    print("Canceled ")
                                    input(menu)
                                else:
                                    print("You make a wrong choise ")
                                    input(menu)
                            elif choise2 == "3":
                                target_TC = input("TC number of the account to be deposited : ")
                                if target_TC in tc_no:
                                    for customer2 in bank.customers:
                                        if target_TC == customer2.tc:
                                            deposited_amount2 = int(input("Amount : "))
                                            if deposited_amount2 <= customer.balance:
                                                approve = input("Do you approve sending ${} to your customer {} ? (Y/N)".format(deposited_amount2,customer2.name))
                                                if approve == "Y" or approve =="y":
                                                    customer.balance -= deposited_amount2
                                                    customer2.balance += deposited_amount2
                                                    print("Deposited your money")
                                                    input(menu)  
                                                elif approve == "N" or approve == "n":
                                                    print("Canceled ")
                                                    input(menu)
                                                else:
                                                     print("You make a wrong choise ")
                                                     input(menu)
                                            else:
                                                print("Balance not enough ")
                                                input(menu)
                            elif choise2 == "4":
                                withdraw_money = int(input("Amount : "))
                                if withdraw_money <= customer.balance:
                                    customer.balance -= withdraw_money
                                    print("Donde process ")
                                    input(menu)
                                else:
                                    print("Balance not enough ")
                                    input(menu)
                            elif choise2 == "Q" or choise2 =="q":
                                print("Logging out of your account. ")
                                break
                            else:
                                print("make a wrong choise,please try again ")
                                input(menu)
    elif choise == "2":
        t = input("Enter your TC : ")
        n = input("Enter your name : ")
        p = input("Enter your password : ")
        bank.become_customer(t,n,p)
        input(menu)
    elif choise == "3":
        print("Logging out,We look forward to seeing yo again :) ")
        quit()
    else:
        input(menu)