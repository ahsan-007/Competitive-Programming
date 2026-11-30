# https://leetcode.com/problems/apply-discount-every-n-orders/description/?envType=daily-question&envId=2026-11-30

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.currentCustomer = 0
        self.discount = discount
        self.productMap = { products[i]:prices[i] for i in range(len(products)) }
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.currentCustomer += 1
        subTotal = sum(self.productMap[pId] * amount[i] for i, pId in enumerate(product))
        if self.currentCustomer % self.n == 0:
            return subTotal * ((100 - self.discount) / 100)
        return subTotal


cashier = Cashier(n=3, discount=50, products=[1,2,3,4,5,6,7], prices=[100,200,300,400,300,200,100])
print(cashier.getBill(product=[1,2], amount=[1,2]))
print(cashier.getBill(product=[3,7], amount=[10,10]))
print(cashier.getBill(product=[1,2,3,4,5,6,7], amount=[1,1,1,1,1,1,1]))
print(cashier.getBill(product=[4], amount=[10]))
print(cashier.getBill(product=[7,3], amount=[10,10]))
print(cashier.getBill(product=[7,5,3,1,6,4,2], amount=[10,10,10,9,9,9,7]))
print(cashier.getBill(product=[2,3,5], amount=[5,3,2]))