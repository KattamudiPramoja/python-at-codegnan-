# Data base
#import reqirements

"""
users ={
        Account:{
                 'name':username'
                 'email': user email'
                 'balance':5000,
                 'password':password
            }
        }
""" 
users ={ 1001:{'name':"swathi",'email':'swathivara@28.com','balance':6000,'password':'1001'},
1002:{'name':"Anusha",'email':'Anushavara@28.com','balance':4000,'password':'1002'}}


# Register Functions
def register(username:str,email:str,balance:int,password:str)->bool:
     return "Register page under development process"

# login Function
def login(account:str,password:str)->bool:
    if account in users:
         if users[account]['password']==password:
              return True
         return False
    return False

# get balance           
def balance(account:int)->str:
     #print("user in balance page")
     return f"Current Balance: {users[account]['balance']}"

# withdraw function
def withdraw(account:int,withdraw_amount:int)->str:
     #print("user in withdraw page")
     curr_balance = users[account]['balance']
     if curr_balance >= withdraw_amount :
          users[account]['balance']-=withdraw_amount
          return f"{withdraw_amount} withdraw successful and \
               current balance is :{users[account]['balance']}"
     
     return "insuficient amount"


# deposite function
def Deposite(account:int,deposite_amount:int)->str:
     #print("user in deposite page")
     users[account]['balance']+=deposite_amount
     return f"{deposite_amount}deposite successful and \
          current balance is:{users[account]['balance']}"

# Transfer function
def transfer(from_acc:int,to_acc:int,transfer_amount:int)->str:
     #print("user in Transfer page")
     def transfer(from_acc:int, to_acc:int, transfer_amount:int) -> str:
     # 1. Invalid amount check
      if transfer_amount <= 0:
        return "Error: Invalid Transfer Amount"
     
     # 2.To check Receiver account is there are not
     if to_acc not in users:
        return "Error: Receiver Account Not Found"
     
     # 3.To check Sender account is there or not
     if from_acc not in users:
        return "Error: Sender Account Not Found"
     
     # 4. Self ki transfer check
     if from_acc == to_acc:
       return "Error: Cannot transfer to same account"

     # 5. Balance check
     if users[from_acc]['balance'] < transfer_amount:
        return "Error: Insufficient Balance"

     # 6. Transfer logic - main return statements ikkada untaay
     users[from_acc]['balance'] -= transfer_amount  # sender nunchi tagginchadam
     users[to_acc]['balance'] += transfer_amount    # receiver ki add cheyadam

     return f"{transfer_amount} Transfer Successful to {users[to_acc]['name']} \nYour Current Balance: {users[from_acc]['balance']}"
     

# ministatement function
def ministatement(account:int):
     #print("user in ministatement page")
     return "ministatement page under development process"

# logout function
def logout():
     print("Bye Bye budy,see you later")
     exit()

# main
if __name__=="__main__":
     print("welcome to the mini Bank")
     print("1. Login \n 2. Register")
     choice = int(input("Enter your choice:"))
     if choice ==1:
           #call login function
          account = int(input("Enter Your Account Number:"))
          password = input("Enter Your Password")
          login_val = login(account=account,password=password)
          while login_val:
               print("1.Get Balance \n 2. withdraw \n 3. Deposite \n 4. Transfer \n 5.Mini_statement \n 6.Logout")
               choice = int(input("Enter Your choice:"))
               if choice == 1:
                  # call Balance Functions
                  balance(account=account)

               elif choice==2:
                    amount = int(input("Enter withdraw amount"))
                    print(withdraw(account=account,withdraw_amount=amount))

               elif choice ==3:
                    amount = int(input("Enter Deposite amount"))
                    print(Deposite(account=account,deposite_amount=amount))

               elif choice==4:
                    receiver = int(input("Enter Receiver Account Number:"))
                    amount=int(input("Enter Transfer amount:"))
                    print(transfer(from_acc=account,to_acc=receiver,transfer_amount=amount))
                    
               elif choice==5:
                    print(ministatement(account=account))

               elif choice==6:
                    logout()

               else:
                    print("please select within the choice 1-6!!")
          else:
               print("Invalid Login credentials")
     elif choice == 2:
          username = input("Enter user name:")
          email = input("Enter email: ")
          initial_deposite = int(input("enter the initial deposite=amount:"))
          password = input("enter your new password:")
          print(register(username=username,email=email,balance=initial_deposite,password=password))
     else:
          print("Invalid choice please select 1 or 2!")