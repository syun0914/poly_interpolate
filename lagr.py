from polynomial import Polynomial as poly

x_set, y_set = [], []
i = 0


def p_i(i: int, data_set: list):
    p = poly('x', 1)
    for j in range(len(data_set)):
        if i == j:
            continue
        p *= poly('x', 1, -data_set[j]) * (1/(data_set[i]-data_set[j]))
    return p


if __name__ == '__main__':
    print('-'*10)
    while True:
        lagr = poly('x', 0)
        x = input('x: ')
        y = input('y: ')
        try:
            x_set.append(int(x))
            y_set.append(int(y))
        except ValueError:
            break
        if i > 0:
            for k in range(len(x_set)):
                lagr += p_i(k, x_set) * y_set[k]
        for i, x in enumerate(lagr.modulus):
            if abs(x-int(x)) < 10**(-11):
                lagr.modulus[i] = int(x)
            if abs(x-int(x)-1) < 10**(-11):
                lagr.modulus[i] = int(x)+1
            if abs(x-int(x)+1) < 10**(-11):
                lagr.modulus[i] = int(x)-1
        print(lagr)
        print(lagr(0))
        i += 1
