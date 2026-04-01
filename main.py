from pydantic import BaseModel


class BankAccount(BaseModel):
    name: str
    amount: int
    
    def withdraw(self, amount: int) -> int:
        self.amount -= amount
        return self.amount
    

acc1 = BankAccount(name="bob",amount=500)
new_balance = acc1.withdraw(100)
print(new_balance)
print(acc1.amount)




    