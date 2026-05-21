
from math import cosh
from pathlib import Path


def sequence_element(x: float, k: int) -> float:

    if k < 1:
        raise ValueError("k має бути >= 1")
    return ((-1) ** k) * (x ** k) / k


def product_value(n: int) -> float:

    if n < 1:
        raise ValueError("n має бути >= 1")
    p = 1.0
    for i in range(1, n + 1):
        p *= (i + 1) / (i + 2)
    return p


def determinant_value(x: float, n: int) -> float:

    if n < 1:
        raise ValueError("n має бути >= 1")
    d0 = 1.0
    d1 = 1 + x * x
    if n == 1:
        return d1
    for _ in range(2, n + 1):
        d2 = (1 + x * x) * d1 - x * x * d0
        d0, d1 = d1, d2
    return d1


def sum_value(n: int) -> tuple[float, list[int]]:

    if n < 1:
        raise ValueError("n має бути >= 1")
    a = [0.0] * (n + 1)
    a[1] = 1.0
    if n >= 2:
        a[2] = 1.0
    for k in range(3, n + 1):
        a[k] = a[k - 1] / k + a[k - 2]
    s = 0.0
    skipped = []
    for k in range(1, n + 1):
        denominator = 1 - a[k]
        if abs(denominator) < 1e-12:
            skipped.append(k)
        else:
            s += (3 ** k) / denominator
    return s, skipped


def ch_taylor(x: float, eps: float) -> tuple[float, int]:

    term = 1.0
    result = term
    k = 1
    while True:
        term *= x * x / ((2 * k - 1) * (2 * k))
        if abs(term) < eps:
            break
        result += term
        k += 1
    return result, k


def read_input() -> tuple[float, int, int, float]:
    path = Path(__file__).with_name("tests") / "input_8_3_2.txt"
    data = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            data[key.strip()] = value.strip()
    return float(data["x"]), int(data["k"]), int(data["n"]), float(data["eps"])


def main() -> None:
    x, k, n, eps = read_input()
    s, skipped = sum_value(n)
    y, terms = ch_taylor(x, eps)
    print("8.3.2")
    print(f"input: x={x}, k={k}, n={n}, eps={eps}")
    print(f"a) x_k = {sequence_element(x, k):.10f}")
    print(f"b) P_n = {product_value(n):.10f}")
    print(f"c) determinant = {determinant_value(x, n):.10f}")
    print(f"d) S_n = {s:.10f}; skipped undefined terms k={skipped}")
    print(f"e) ch Taylor = {y:.10f}; math.cosh = {cosh(x):.10f}; terms = {terms}; diff = {abs(y - cosh(x)):.3e}")


if __name__ == "__main__":
    main()
