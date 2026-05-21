
from math import factorial, sin
from pathlib import Path


def sequence_element(x: float, k: int) -> float:

    if k < 1:
        raise ValueError("k має бути >= 1")
    return x ** k / k


def product_value(n: int) -> float:

    if n < 1:
        raise ValueError("n має бути >= 1")
    p = 1.0
    for i in range(1, n + 1):
        p *= 1 / factorial(i + 1)
    return p


def determinant_value(n: int) -> int:

    if n < 1:
        raise ValueError("n має бути >= 1")
    d_prev2 = 1      # D_0
    d_prev1 = 2      # D_1
    if n == 1:
        return d_prev1
    for _ in range(2, n + 1):
        d_current = 2 * d_prev1 - 3 * d_prev2
        d_prev2, d_prev1 = d_prev1, d_current
    return d_prev1


def sum_value(n: int) -> int:

    if n < 1:
        raise ValueError("n має бути >= 1")
    a = [0] * (n + 1)
    a[1] = 0
    if n >= 2:
        a[2] = 1
    for k in range(3, n + 1):
        a[k] = a[k - 1] + k * a[k - 2]
    return sum((2 ** k) * a[k] for k in range(1, n + 1))


def sin_taylor(x: float, eps: float) -> tuple[float, int]:

    term = x
    result = term
    k = 1
    while abs(term) > eps:
        term *= -x * x / ((2 * k) * (2 * k + 1))
        result += term
        k += 1
    return result, k


def read_input() -> tuple[float, int, int, float]:
    path = Path(__file__).with_name("tests") / "input_8_3_1.txt"
    data = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            data[key.strip()] = value.strip()
    return float(data["x"]), int(data["k"]), int(data["n"]), float(data["eps"])


def main() -> None:
    x, k, n, eps = read_input()
    y, terms = sin_taylor(x, eps)
    print("8.3.1")
    print(f"input: x={x}, k={k}, n={n}, eps={eps}")
    print(f"a) x_k = {sequence_element(x, k):.10f}")
    print(f"b) P_n = {product_value(n):.10e}")
    print(f"c) determinant = {determinant_value(n)}")
    print(f"d) S_n = {sum_value(n)}")
    print(f"e) sin Taylor = {y:.10f}; math.sin = {sin(x):.10f}; terms = {terms}; diff = {abs(y - sin(x)):.3e}")


if __name__ == "__main__":
    main()
