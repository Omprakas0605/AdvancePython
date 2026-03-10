class RetailStore:
    products = {
        "Rice": 50,
        "Oil": 120,
        "Sugar": 40,
        "Soap": 30
    }
    cart = {}
    transactions=[]
    discount_percent=10
    def scan_product(self, product_name, quantity):
        if product_name in RetailStore.products:
            price = RetailStore.products[product_name]
            RetailStore.cart[product_name] = quantity * price
            print(product_name, "added to cart")
        else:
            print("Product not available")
    def generate_bill(self):
        total = 0
        print("\nBILL")
        for item, amount in RetailStore.cart.items():
            print(item, ":", amount)
            total += amount
        discount = (total * RetailStore.discount_percent) / 100
        final_amount = total - discount
        print("Total:", total)
        print("Discount:", discount)
        print("Final Amount:", final_amount)
        RetailStore.transactions.append(final_amount)
        RetailStore.cart.clear()
    def show_transactions(self):
        print("\nAll Transactions:")
        for t in RetailStore.transactions:
            print("Bill Amount:", t)
store = RetailStore()
store.scan_product("Rice", 2)
store.scan_product("Soap", 3)
store.generate_bill()
store.show_transactions()