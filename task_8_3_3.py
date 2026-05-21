
from math import factorial, log1p
from pathlib import Path


def sequence_element(x: float, k: int) -> float:

    if k < 0:
        raise ValueError("k має бути >= 0")
    return x ** k / (factorial(k + 1) * factorial(k))


def product_value(n: int) -> float:

    if n < 1:
        raise ValueError("n має бути >= 1")
    p = 1.0
    for i in range(1, n + 1):
        p *= 2 + 1 / factorial(i)
    return p


def determinant_value(a: float, n: int) -> float:
    """Визначник тридіагональної матриці: головна діагональ a, сусідні діагоналі 1."""
    if n < 1:
        raise ValueError("n має бути >= 1")
    d0 = 1.0
    d1 = a
    if n == 1:
        return d1
    for _ in range(2, n + 1):
        d2 = a * d1 - d0
        d0, d1 = d1, d2
    return d1


def sum_value(n: int) -> float:
    if n < 1:
        raise ValueError("n має бути >= 1")
    a = [0.0] * (n + 1)
    a[1] = 1.0
    if n >= 2:
        a[2] = 1.0
    for k in range(3, n + 1):
        a[k] = a[k - 1] + a[k - 2] / k
    return sum(factorial(k) / a[k] for k in range(1, n + 1))


def ln_taylor(x: float, eps: float) -> tuple[float, int]:
    if abs(x) >= 1:
        raise ValueError("для цього ряду потрібно |x| < 1")
    k = 1
    term = x
    result = 0.0
    while abs(term) >= eps:
        result += term
        k += 1
        term = ((-1) ** (k + 1)) * (x ** k) / k
    return result, k - 1


def read_input() -> tuple[float, int, int, float, float]:
    path = Path(__file__).with_name("tests") / "input_8_3_3.txt"
    data = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            data[key.strip()] = value.strip()
    return float(data["x"]), int(data["k"]), int(data["n"]), float(data["eps"]), float(data["a"])


def main() -> None:
    x, k, n, eps, a = read_input()
    y, terms = ln_taylor(x, eps)
    print("8.3.3")
    print(f"input: x={x}, k={k}, n={n}, eps={eps}, a={a}")
    print(f"a) x_k = {sequence_element(x, k):.10f}")
    print(f"b) P_n = {product_value(n):.10f}")
    print(f"c) determinant = {determinant_value(a, n):.10f}")
    print(f"d) S_n = {sum_value(n):.10f}")
    print(f"e) ln(1+x) Taylor = {y:.10f}; math.log1p = {log1p(x):.10f}; terms = {terms}; diff = {abs(y - log1p(x)):.3e}")


if __name__ == "__main__":
    main()
