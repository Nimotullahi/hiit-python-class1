class Trianlge:
    #This is not necessary
    a = 3
    b = 10
    c = 5

    def __init__ (self, side1, side2, side3):
        self.a = side1
        self.b = side2
        self.c = side3

    def perimeter(self):
        per = self.a + self.b + self.c
        print(f"The perimeter is: {per}")
        return per


t1 = Trianlge(10,15,78)
t2 = Trianlge(97,76,33)
print(t1.b)

t1.perimeter()
t2.perimeter()

value = t1.perimeter()
print(value)