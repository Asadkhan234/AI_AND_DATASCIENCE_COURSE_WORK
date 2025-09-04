bank_acc = []


def Account():
    while True:
        print('1 : Open Account!')
        print('2 : Deposit Money!')
        print('3 : Widthraw Money!')
        print('4 : Cheack balance!')
        print('5 : Exit!')
        choice  = int(input('1 to 5 :'))
        if choice == 1:
            open_account()
        
        elif choice == 2:
            deposit_amount()
        
        elif choice == 3:
            withdraw()
        
        elif choice == 4:
            balance()
        
        elif choice == 5:
            print('Thanks For Using Our Bank System!')
            break
        else:
            print('Invalid User!')
        
def open_account():
    name = input('Enter Your name?')
    Acc_number = str(len(bank_acc)+1000)
    initial_deposit = int(input('Enter Your Amount!'))
    Cnic = input('Enter your Cnic :  ')
    
        
        
    new_account = {
        'Acc_title' : name,
        'Account_number':Acc_number,
        'balance' : initial_deposit,
        'Cnic' : Cnic
        
    }

    bank_acc.append(new_account)
    print('Account Created Succesfully!')
    print(f'Name : {name}')
    print(f'Account_number : {Acc_number}')
    print(f'Balance : {initial_deposit}')
    print(f'Cnic : {Cnic}')



def deposit_amount():
    acc_num = input('Enter Your Account Number?')
    amount = int(input('Enter your Amount!'))
    Cnic = input('Enter Your Cnic ?')
    found = False
    for account in bank_acc:
        if account['Account_number'] == acc_num:
            found = True  # mark account as found
            if account['Cnic'] == Cnic:
                account['balance'] += amount
                print('Correct Cnic!')
                print(f"Deposit successful. New balance: {account['balance']}")
            else:  
                print('Your Cnic Is Wrong!')
            break  # exit loop after processing
    if not found:
        print("Account Not Found!")



def withdraw():
    acc_num = input('Enter Your Account Number?')
    amount = int(input('Enter your Amount!'))
    found = False  # flag to check if account was found

    for account in bank_acc:
        if account['Account_number'] == acc_num:
            found = True  # mark that account is found
            if account['balance'] >= amount:
                account['balance'] -= amount
                print(f"Withdrawal successful. New balance: {account['balance']}")
            else:
                print("Insufficient balance!")
            break  # exit loop once account is processed

    if not found:
        print('Account not found!')
           



def balance():
    acc_no = input('Enter Your Account No : ')
    for acount in bank_acc:
            if acount['Account_number'] == acc_no: 
                balance = acount['balance']
                print(f'Your Current balance is : {balance}')
            else:
                print('Invalid Account Number!')
        