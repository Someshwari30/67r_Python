class Bank_account:
    def __init__(self,name,account_num,pin,bal=0):
        self.name = name
        self.account_num = account_num
        self.pin = pin
        self.bal = bal
    def credit(self,amount):
        for i in range(1,4):
            n = int(input("Enter your pin: "))
            if n == self.pin:
                if amount >= 0:
                    self.bal += amount
                    print(f'CREDITED AMOUNT,{amount}')
                    print(f'NEW BALANCE,{self.bal}')
                    break
                else:
                    print("INVALID AMOUNT")
                    break
            else:
                print(f"You Entered an Invalid Pin,{i}")
        else:
            print("Too many attempts,access denied")
    def debit(self,amount):
        for i in range(1,4):
            n = int(input("Enter your pin: "))
            if n == self.pin:
                if amount <= self.bal and amount > 0:
                    self.bal -= amount
                    print(f'DEBITED AMOUNT,{amount}')
                    print(f'REMAINING BALANCE,{self.bal}')
                    break
                else:
                    print("INSUFFICIENT BALANCE")
                    break
            else:
                print(f"You Entered an Invalid Pin,{i}")
        else:
            print("Too many attempts,access denied")
    def balance(self):
        print(f'AVAILABLE BALANCE,{self.bal}')
    def change_pin(self):
        old = int(input("Enter an old pin: "))
        if old == self.pin:
            new = int(input("Enter an new pin: "))
            self.pin = new
            print("Pin changed Succesfully....!")
        else:
            print("Incorrect old pin.")

acc = Bank_account("Someshwari","Somu123",456123,5000)

print("\n-----CHECK ATM DETAILS HERE-----")
print("1.BALANCE")
print("2.ACCOUNT NUMBER")
print("3.PIN NUMBER")
print("4.CREDITED AMOUNT")
print("5.DEBITED AMOUNT")
print("6.CHANGE PIN")
print("7.EXIT")
while True:
    n = int(input("Enter your option: "))
    if n == 1:
        acc.balance()
    elif n == 2:
        print(acc.account_num)
    elif n == 3:
        print(acc.pin)
    elif n == 4:
        acc.credit(500)
    elif n == 5:
        acc.debit(200)
    elif n == 6:
        acc.change_pin()
    elif n == 7:
        print("Thank you...!,Visit Again.")
        break
    else:
        print("Invalid Option.Please try again.")