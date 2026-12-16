class Counter:
    def __init__(self,start=0):
        self.start=start
    def increase(self,step=1):
        self.start+=step
        return self.start
    def reset(self):
        self.start=0
        return self.start
count1=Counter(10)
count2=Counter(20)
print(count1.increase(3))
print(count2.reset())