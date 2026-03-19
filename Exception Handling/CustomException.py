class OutOfStockError(Exception):
    pass

class InvalidProductIDError(Exception):
    pass

products={"P101":5,"P102":0}

def buy(pid,qty):
    try:
        if pid not in products:
            raise InvalidProductIDError("Invalid Product ID")
        if products[pid] < qty:
            raise OutOfStockError("Product out of stock")
        products[pid]-=qty
        print("Purchase successful")
    except Exception as e:
        print(e)

buy("P101",2)
buy("P200",1)
buy("P102",1)