class Test1:
    def __init__(self) -> None:
        self.w1 = 2
        self.w2 = 3
        self.b = 1
        self.result = None

    def run(self, value):
        value = value * self.w1
        b = self.b * self.w2
        return value + b


test1_object = Test1()
print(test1_object.run(5))
