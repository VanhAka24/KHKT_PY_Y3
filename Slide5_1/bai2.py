class BankAccount:
    def __init__(self, account_number, balance=0):
        self._account_number = account_number 
        self._balance = balance
        
    def get_account_number(self):
        return self._account_number

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Đã nạp +{amount:,} VNĐ. Số dư hiện tại: {self._balance:,} VNĐ.")
        else:
            print("Số tiền nạp phải lớn hơn 0.")

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Đã rút -{amount:,} VNĐ. Số dư hiện tại: {self._balance:,} VNĐ.")
        else:
            print("Số dư không đủ hoặc số tiền rút không hợp lệ.")

    def get_balance(self):
        return self._balance

acc = BankAccount("123456789", 500000)
print(f"Số tài khoản: {acc.get_account_number()}")
acc.deposit(200000)
acc.withdraw(150000)