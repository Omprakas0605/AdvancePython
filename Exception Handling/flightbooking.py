seats=5

def book(name,payment):
    global seats
    try:
        if name=="":
            raise Exception("Invalid passenger details")
        if seats<=0:
            raise Exception("Seat not available")
        if payment not in ["card","upi"]:
            raise Exception("Payment failure")
        seats-=1
        print("Ticket booked")
    except Exception as e:
        print(e)

def cancel():
    global seats
    seats+=1
    print("Ticket cancelled")

book("Rahul","card")
book("","upi")
book("Aman","cash")