# def main():
#     print("Hello from calc-project!")


# if __name__ == "__main__":
#     main()

import math
from utils import sub, Calc
from my_math.utils import calculator
from my_math.complex.utils import scientific_calculator

if __name__ == "__main__":
   
    print(sub(5, 1))

    calculator = calculator()

    print(calculator.add(6, 2))
    print(calculator.mod(5, 2))

    calc = Calc()

    print(calc.add(4, 2))


    scientific_calc = scientific_calculator()
    print(scientific_calc.sin(math.pi / 2))
    print(scientific_calc.cos(0))

