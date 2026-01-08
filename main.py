import mysql.connector
from tabulate import tabulate
import time as t

con = mysql.connector.connect(host="localhost",user="root",password="DHARINEE18",database="python_atm_project_database")
c = con.cursor()

def deposit_amount(amount,pin):
    sql = "UPDATE USERS_DATA SET BALANCE = BALANCE + %s WHERE USER_PIN_CODE = %s"
    c.execute(sql,(amount,pin,))
    con.commit()
    print("Processing......")
    t.sleep(2)
    print(f"{amount} has been Deposited...")

def check_balance(re_pin):
    sql = "SELECT BALANCE FROM USERS_DATA WHERE USER_PIN_CODE = %s"
    c.execute(sql,(re_pin,))
    result = c.fetchone()
    print(tabulate([result],headers="Balance"))


def with_draw_amount(amount,pin):
    s = "SELECT BALANCE FROM USERS_DATA WHERE USER_PIN_CODE = %s"
    c.execute(s,(pin,))
    result = c.fetchone()
    if result[0] >= amount:
         sql = "UPDATE USERS_DATA SET BALANCE = BALANCE - %s WHERE USER_PIN_CODE = %s"
         c.execute(sql,(amount,pin,))
         con.commit()
         print("Please Wait.....")
         t.sleep(3)
         print(f"{amount} has been withdrawn!!!")
    else:
        print("Your Balance is not sufficient")

def customer_details(pin):
    sql = "SELECT USER_ID,USER_PIN_CODE,USER_NAME,BALANCE FROM USERS_DATA WHERE USER_PIN_CODE = %s"
    c.execute(sql,(pin,))
    result = c.fetchone()
    final_details = tabulate([result],headers=["USER_ID","USER_PIN_CODE","USER_NAME","BALANCE"])
    print(final_details)

print("__________________________________________WELCOME TO THE ATM__________________________________________")
while True:
       print("1.Existing User \n2.New User")
       user_choice = int(input("Enter your choice (1-2): "))
       if user_choice == 1:

             pin = int(input("Enter The ATM_Pin to Access: "))
             sql = "SELECT * FROM USERS_DATA WHERE USER_PIN_CODE = %s"
             c.execute(sql, (pin,))
             access = c.fetchone()

             if access:
                 print("Welcome....")
                 while True:
                  print("1.Deposit Amount \n2.View Balance \n3.With_Draw_Amount \n4.View_Your_Details \n5.Exit")
                  choice = int(input("Enter Your Choice Based on the above details: "))
                  if choice == 1:
                   amount = int(input("Enter Your Amount: "))
                   deposit_amount(amount,pin)

                  elif choice == 2:
                   re_pin = int(input("Enter The Pin to View Balance: "))
                   if re_pin == pin:
                       check_balance(re_pin)
                   else:
                       print("Wrong Pin....")

                  elif choice == 3:
                   amount = int(input("Enter the amount: "))
                   if amount > 10000:
                       print("You Can Withdraw amount minimum of 10000!!!")
                   else:
                       with_draw_amount(amount,pin)

                  elif choice == 4:
                   re_pin = int(input("Enter The Pin To View Your Details: "))
                   customer_details(re_pin)

                  elif choice == 5:
                   print("Thank You For Visiting Us....")
                   break

       elif user_choice == 2:
                while True:
                 user_pin_code = int(input("Enter the Pin: "))
                 re_user_pin_code = int(input("Re_Enter the Pin to Confirm: "))
                 if user_pin_code == re_user_pin_code:
                    user_name = input("Enter your name: ")
                    balance = int(input("Enter the minimum balance of Rs.500: "))
                    if balance >= 500:
                        sql = "INSERT INTO USERS_DATA (USER_PIN_CODE,USER_NAME,BALANCE) VALUES (%s,%s,%s)"
                        c.execute(sql,(user_pin_code,user_name,balance))
                        con.commit()
                        print("Account Created....")
                        print("Welcome To Be An Part Of Our Family....")
                        break
                    else:
                        print("Please add minimum amount of 500")

       else:
           print("You Entered Wrongly Please Try Again.....")


