import functools


class LengthError(Exception):
    ...


class SymbolError(Exception):
    ...


class DegreeError(Exception):
    ...


class Polynomial:
    def __init__(self, symbol: str, *modulus: list):
        if not isinstance(symbol, str):
            raise TypeError
        if len(symbol) != 1:
            raise LengthError
        self.symbol = symbol
        self.modulus = list(modulus)
        self.degree = len(modulus) - 1

    def __str__(self):
        result = []
        symbol = self.symbol
        modulus = self.modulus
        degree = self.degree
        for i, f in enumerate(modulus):
            deg = degree - i
            if f == 0:
                continue
            elif deg > 0 and f == 1:
                result += [f'{symbol}^{deg}' if deg > 1 else symbol]
            elif deg > 0 and f == -1:
                result += [f'-{symbol}^{deg}' if deg != 1 else '-' + symbol]
            elif deg == 0:
                result += [str(f)]
            elif deg == 1:
                result += [f'{f:g}{symbol}']
            else:
                result += [
                    f'{f:g}{symbol}^{deg}'
                ]
        return ' + '.join(result).replace(' + -', ' - ')

    def pad(self, length):
        return [0]*abs(length-self.degree-1)+self.modulus

    def __add__(self, other):
        if self.symbol == other.symbol:
            max_degree = max(self.degree, other.degree)
            return Polynomial(
                self.symbol,
                *[
                    x+y for x, y in zip(
                        self.pad(max_degree + 1),
                        other.pad(max_degree + 1)
                    )
                ]
            )
        else:
            raise SymbolError

    def __neg__(self):
        return Polynomial(self.symbol, *[-f for f in self.modulus])

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, Polynomial):
            if self.symbol != other.symbol:
                raise SymbolError
            # 곱셈 결과의 최대 차수는 두 다항식의 차수 합
            result_degree = self.degree + other.degree
            result = [0] * (result_degree + 1)
            for i, a in enumerate(self.modulus):
                for j, b in enumerate(other.modulus):
                    result[i + j] += a * b
            return Polynomial(self.symbol, *result)
        elif isinstance(other, (int, float)):
            return Polynomial(self.symbol, *[f * other for f in self.modulus])
        else:
            raise TypeError("곱할 수 없는 타입입니다.")

    def __pow__(self, n):
        return functools.reduce(lambda a, b: a * b, [self]*n)

    def __call__(self, x):
        S = 0
        for i, j in enumerate(self.modulus):
            S += j*x**(self.degree-i)
        return S

    def solve(self):
        if self.degree == 2:
            ms = self.modulus
            D = ms[1]**2-4*ms[0]*ms[2]
            return f"{self.symbol} = {ms[1]}±√({D})/{2*ms[0]}"
        else:
            raise DegreeError
