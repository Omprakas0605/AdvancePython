stock={"laptop":5,"phone":3}
orders={}

def order(item,qty,coupon,pay):
    try:
        if item not in stock:
            raise Exception("Product not found")
        if stock[item] < qty:
            raise Exception("Out of stock")
        if coupon!="" and coupon!="SAVE10":
            raise Exception("Invalid coupon code")
        if pay not in ["card","upi","cod"]:
            raise Exception("Invalid payment method")
        stock[item]-=qty
        orders[item]=qty
        print("Order placed")
    except Exception as e:
        print(e)

def return_order(item):
    try:
        if item not in orders:
            raise Exception("Order not found")
        stock[item]+=orders[item]
        del orders[item]
        print("Refund processed")
    except Exception as e:
        print(e)