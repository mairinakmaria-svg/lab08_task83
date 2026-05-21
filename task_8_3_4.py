
from math import factorial
from pathlib import Path


def sequence_element(x: float, k: int) -> float:
    if k < 0:
        raise ValueError("k має бути >= 0")
    return ((-1) ** k) * (x ** k) / factorial(k * k + k)


def product_value(n: int) -> float:

    if n < 2:
        raise ValueError("n має бути >= 2")
    p = 1.0
    for i in range(2, n + 1):
        p *= 1 - 1 / (i * i)
    return p


def determinant_value(n: int) -> float:
    if n < 1:
        raise ValueError("n має бути >= 1")
    diag = [0.0] * (n + 1)
    lower = [0.0] * (n + 1)
    upper = [0.0] * (n + 1)
    diag[1] = 1
    if n >= 2:
        upper[1] = 2
        lower[2] = 3
        diag[2] = 4
        upper[2] = 3
    for i in range(3, n + 1):
        lower[i] = 2
        diag[i] = 5
        if i < n:
            upper[i] = 3
    d0 = 1.0
    d1 = diag[1]
    if n == 1:
        return d1
    for k in range(2, n + 1):
        d2 = diag[k] * d1 - lower[k] * upper[k - 1] * d0
        d0, d1 = d1, d2
    return d1


def sum_value(n: int) -> float:
    if n < 1:
        raise ValueError("n має бути >= 1")
    a = [0.0] * (n + 1)
    a[1] = 0.0
    if n >= 2:
        a[2] = 1.0
    for k in range(3, n + 1):
        a[k] = a[k - 1] + a[k - 2] / factorial(k - 1)
    return sum(factorial(k) * a[k] for k in range(1, n + 1))


def inverse_taylor(x: float, eps: float) -> tuple[float, int]:

    if abs(x) >= 1:
        raise ValueError("для цього ряду потрібно |x| < 1")
    k = 0
    term = 1.0
    result = 0.0
    while abs(term) >= eps:
        result += term
        k += 1
        term *= -x
    return result, k


def read_input() -> tuple[float, int, int, float]:
    path = Path(__file__).with_name("tests") / "input_8_3_4.txt"
    data = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            data[key.strip()] = value.strip()
    return float(data["x"]), int(data["k"]), int(data["n"]), float(data["eps"])


def main() -> None:
    x, k, n, eps = read_input()
    y, terms = inverse_taylor(x, eps)
    exact = 1 / (1 + x)
    print("8.3.4")
    print(f"input: x={x}, k={k}, n={n}, eps={eps}")
    print(f"a) x_k = {sequence_element(x, k):.10e}")
    print(f"b) P_n = {product_value(n):.10f}")
    print(f"c) determinant = {determinant_value(n):.10f}")
    print(f"d) S_n = {sum_value(n):.10f}")
    print(f"e) 1/(1+x) Taylor = {y:.10f}; exact = {exact:.10f}; terms = {terms}; diff = {abs(y - exact):.3e}")


if __name__ == "__main__":
    main()
