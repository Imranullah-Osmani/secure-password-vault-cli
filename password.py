import sys
import re
import secrets
import string
import pandas as pd
from fpdf import FPDF
from datetime import datetime
title = print("""
_______________________________________________________________________________________________________________________________________
                    Welcome To The Secure Password Vault
_______________________________________________________________________________________________________________________________________""")
menu = ("""
1️⃣   Register 
2️⃣   Login
3️⃣   Exit """)
sign_menu = ("""
📋  Password Vault Main Menu
            ...
1️⃣   Add New Password
2️⃣   View All Passwords
3️⃣   Update Password
4️⃣   Delete Password
5️⃣   Search Password
6️⃣   Generate Secure Password  🔐
7️⃣   Export Passwords To CSV  📑
8️⃣   Backup Password Vault To PDF 🗄️
9️⃣   Logout
__________________________________________""")
register = {}
passwords = {}
date = datetime.now().strftime("%Y-%m-%d %H:%M")
def main():
    while True:
        try:
            print(menu)
            choice = int(input("\n➡️   Enter Your Choice: "))
            if choice == 1:
                menu_1(choice)

            elif choice == 2:
                menu_2(choice)

            elif choice == 3:
                sys.exit("Good Bye")

            else :
                print("🎯  Enter Digit From Shown Numbers")

        except ValueError:
            print("""⚠️  Choice Should Be Only Numbers""")

def menu_1(r):
        while True:
            try:
                user_name1 = input("\n 0: Menu\n📝  Enter Your User Name: ").title().strip()
                space_problem = user_name1.replace(" ", "").isalpha()

                if user_name1 in "0":
                    break

                elif not space_problem:
                    raise ValueError
                
                elif user_name1 in register:
                        print("⚠️  Username Exists, Please Use Different Username")
                        continue
                
                while True:
                    password1 = input("\n🔐  Enter Your Master Password: ")

                    if not len(password1) >= 5:
                        print("⚠️  Password Lenght Should Be At Least 5 Characters")
                        continue

                    elif not len(password1) <= 14:
                        print("⚠️  Too Long Password, Maximum Password Lenght Is 14")
                        continue

                    break
                print("""\n✅  Registered Successfully!
__________________________________________""")
                
                register [user_name1] = {password1}
                for n, p1 in register.items():
                    for p in p1:
                        print(f"Your name is {n} and your passwrod is {p}")
                    
                break
            except ValueError:
                print("""⚠️  Name Should Include only alphabit latters""")
def menu_2(s):
        while True:
            try:
                if not register:
                    print("⚠️  No Exits Account Yet, Please Register First")
                    break
                user_name = input("\n 0: Menu\n📝  Enter Your User Name: ").title()
                if user_name == "0":
                    break
                elif not user_name in register:
                    raise ValueError
                else:
                    while True:
                        try :
                            password = input("\n 0: Menu\n🔐  Enter Your Master Password: ")
                            if password == "0":
                                break
                            if not password in register[user_name]:
                                raise ValueError
                            print("""\n✅  Login Successfully!
          
__________________________________________""") 
                            while True:
                                try:
                                    print(sign_menu)
                                    sign_choice = int(input("\n➡️   Enter Your Choice: "))
                                    if sign_choice == 1:
                                        while True:
                                            try:
                                                account_name = input("\n📌  Account Name: ").title()                                               
                                                if not account_name.replace(" ", "").isalpha():
                                                    print("Account Name Should Contain Latters")
                                                    continue

                                                if not len(account_name) >=3:
                                                    print("Invalid Name")
                                                    continue
                                                elif account_name in passwords:
                                                    print("📋  Account Name Exists, Use Different Name ")
                                                    continue
                                                while True:
                                                    email = input("📌  Username/Email: ")
                                                    if check_email(email):
                                                        break

                                                while True:
                                                    new_password = input("📌  Password: ")
                                                    if not len(new_password) >= 5:
                                                        print("⚠️  Password Lenght Should Be At Least 5 Characters\n")
                                                        continue

                                                    elif not len(new_password) <= 14:
                                                        print("⚠️  Too Long Password, Maximum Password Lenght Is 14\n")
                                                        continue
                                                    print("""\n✅  Password added successfully
______________________________________""")
                                                    break
                                                passwords[account_name] = {"password": new_password, "email":email}
                                                break
                                            except ValueError:
                                                print("here is the mistake")

                                    elif sign_choice == 2:
                                        if not passwords:
                                            print("\n❌  No Stored Password Yet!")
                                        else:
                                            print("""
📋 Your Stored Passwords:
____________________________________________________________________________
Account           | Username/Email                     | Password
____________________________________________________________________________""")
                                            
                                            for every, info in passwords.items():
                                                print(f"""{every:<18}| {info["email"]:<35}| {info["password"]}""")
                                    elif sign_choice == 3:
                                        while True:
                                            search = input("\n0: Menu\n🔍  Enter Account Name To Update: ").title()
                                            if search == "0":
                                                break
                                            if not search in passwords : 
                                                print("❌  Account Name Dose Not Exites")
                                                continue
                                            while True:
                                                enter_new_password = input(f"\n📌  Enter New Password for '{search}' Account: ")
                                                if not len(enter_new_password) >= 5:
                                                    print("⚠️  Password Lenght Should Be At Least 5 Characters")
                                                    continue

                                                elif not len(enter_new_password) <= 14:
                                                    print("⚠️  Too Long Password, Maximum Password Lenght Is 14")
                                                    continue
                                                break
                                            print(f"\n✅  {search} Account Password Update Successfully")
                                            new_password = enter_new_password
                                            break
                                        
                                    elif sign_choice == 4:
                                        while True:
                                            delete = input("\n0: Menu\nEnter Account Name To Delete: ").title()
                                            if delete in "0":
                                                break
                                            if not delete in passwords:
                                                print("❌  Account Dose Not Exists!")
                                                continue
                                            print(f"""
❌ Account Delete

Account: {delete}
Username/Email: {passwords[account_name]['email']}
password: {passwords[account_name]['email']}
 """)
                                            del passwords[delete]
                                            break
                                    elif sign_choice == 5:
                                        while True:
                                            search = input("\n0: Menu\n🔍  Enter Account Name To Search: ").title()
                                            if search == "0":
                                                break
                                            if not search in passwords:
                                                print("❌  Account Name Dose Not Exist!")
                                                continue
                                            print(f"""
✅  Account Found 
                                              
Account: {search}
Username/Email: {passwords[account_name]['email']}
Password: {passwords[account_name]['password']}""")
                                            break
                                           
                                    elif sign_choice == 6:
                                        generate_password()
                                    elif sign_choice == 7:
                                        
                                        
                                        while True:
                                            if not passwords:
                                                print("\n❌  No Stored Password Yet!")
                                                break
                                            print("\n📑  Export Passwords To CSV")
                                            file_name = input("\n0: Menu\nEnter File Name To Export: ")
                                            if file_name in "0":
                                                break
                                            if not file_name.endswith(".csv"):
                                                print("""⚠️  File Should Ends With .csv\n""")
                                                continue
                                            
                                            
                                            df=pd.DataFrame([
                                                {"account name": account, "password": info["password"], "email": info["email"]}
                                                for account, info in passwords.items()
                                                ])
                                            print(df)
                                            df.to_csv(file_name, index= False)
                                            print("✅  Passwords Exported Successfully!")
                                            break
                                    elif sign_choice == 8:
                                        while True:
                                            if not passwords:
                                                print("\n❌  No Stored Password Yet!")
                                                break
                                            print(f"\n🗄️  Backing Up Your Vault......\n✅  Vault Backup Created as Buckup_{date}.pdf")
                                            pdf = FPDF()
                                            pdf.add_page()
                                            pdf.set_font("Arial", style="B", size=15)
                                            pdf.cell(200, 10, txt="Exported Passwords", ln=True)
                                            df=pd.DataFrame([
                                                {"account name": account, "password": info["password"], "email": info["email"]}
                                                for account, info in passwords.items()
                                                ])
                                            for index, row in df.iterrows():
                                                pdf.cell(200, 10, txt=f"Account name: {row['account name']} - Email: {row['email']} - Password: {row['password']}", ln=True)

                                            pdf.output(f"new.pdf")
                                            break
                                        
                                    elif sign_choice == 9:
                                        print("\n Logging out...!")
                                        break
                                except ValueError:
                                    print("you are going to do something worng ")
                            break
                        except ValueError:
                            print("❌  Worng Password")
                break
            except ValueError:
                print("❌  Username Dose Not Exits")


def check_email(e):
        if e:= re.match(r"^\w+@(\w+\.)?(gmail)\.com$", e):
            return True
        else :
            print("Username/Email Shourd Be Email? (E.g. osmani@gmail.com)\n")
            return False
    




def generate_password():
    print("\n🛠️  Generate Secure Password")
    while True:
        try:
            pass_lenght = int(input("Enter Desired password lenght (e.g. 14): "))
            if not pass_lenght <= 14:
                print("⚠️  Sorry, Maximum Lenght is 14\n")
                continue
        except ValueError:
            print("⚠️  Password Lenght Should Be (1, 2...., 14)\n")
            continue
        while True:
            number = input("include Numbers? (Y/N): ").upper()
            if not number in (["Y", "N"]):
                print("""Please Enter "Y" For Yes, "N" For No\n""")
                continue 
            break
        while True:
            symbol = input("include symbols? (Y/N): ").upper()
            if not symbol in (["Y", "N"]):
                print("""Please Enter "Y" For Yes, "N" For No\n""")
                continue
            break
        set_password = string.ascii_letters
        if number in (["y", "Y"]):
            set_password+= string.digits
        if symbol in (["y", "Y"]):
            set_password+= string.punctuation
        generate_password = ''.join(secrets.choice(set_password) for _ in range(pass_lenght)) 
        print(f"\n🔐  Generated Password: {generate_password}")
        break

if __name__ == "__main__":
    main()