import cmath
class scientific_calculator():  
    def sin(self, angle):
        return cmath.sin(angle)

    def cos(self, angle):
        return cmath.cos(angle)

    def tan(self, angle):
        return cmath.tan(angle)

    def sqrt(self, value):
        return cmath.sqrt(value)

    def log(self, value, base=cmath.e):
        return cmath.log(value, base)