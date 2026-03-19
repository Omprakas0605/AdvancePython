class Bank:
    def __init__(self):
        self.acc={"101":5000,"102":3000}
    def transfer(self,frm,to,amt):
        try:
            if frm not in self.acc or to not in self.acc:
                raise Exception("Incorrect account number")
            if amt>self.acc[frm]:
                raise Exception("Overdraft")
            import time
            start=time.time()
            time.sleep(2)
            if time.time()-start>3:
                raise Exception("Transaction timeout")
            self.acc[frm]-=amt
            self.acc[to]+=amt
            print("Transaction successful")
        except Exception as e:
            print(e)
    def show(self):
        print(self.acc)
b=Bank()
while True:
    c=input("1.Transfer 2.Show 3.Exit:")
    if c=="1":
        f=input("From:")
        t=input("To:")
        a=int(input("Amount:"))
        b.transfer(f,t,a)
    elif c=="2":
        b.show()
    elif c=="3":
        break