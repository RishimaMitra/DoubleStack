class DoubleStack:
    def __init__(self,n):
        self.size= n
        self.ar = [None]*n
        self.top1 = (self.size//2)+1
        self.top2 = self.size//2
        print("Size:",self.size//2+1)

    def push1(self,x):
        if self.top1>0 :
            self.top1 = self.top1  - 1
            self.ar[self.top1] = x
        else:
            print("There was a stack oveflow so ",x," could not be inserted")

    def push2(self,x):
        if self.top2 < self.size -1:
            self.top2 = self.top2+1
            self.ar[self.top2] = x
        else:
            print("There was a stack oveflow so ",x," could not be inserted")


    def pop1(self):
        if self.top1<= self.size//2:
            x = self.ar[self.top1]
            self.top1 = self.top1 + 1
            return x
        else :
            print("Stack underflow")
            exit(1)

    def pop2(self):
        if self.top2>= self.size//2+1:
            x = self.ar[self.top2]
            self.top1 = self.top1 - 1
            return x
        else :
            print("Stack underflow")
            exit(1)


obj = DoubleStack(5)
obj.push1(10)
obj.push1(60)
obj.push2(50)
obj.push2(70)
obj.push1(90)
print("The popped element is: ", str(obj.pop1()))
print("The popped element is: ", str(obj.pop2()))


