
class Wallet:
    def __init__(self, balance=0):
        self._balance = max(0, balance)

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            return False

        self._balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance:
            return False

        self._balance -= amount
        return True

w = Wallet(100)
print(w.withdraw(120))
print(w.balance)       
print(w.withdraw(30)) 
print(w.balance)     
