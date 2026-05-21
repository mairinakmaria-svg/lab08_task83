
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
PROGRAMS = [
    "task_8_3_1.py",
    "task_8_3_2.py",
    "task_8_3_3.py",
    "task_8_3_4.py",
]


def main() -> None:
    full_output = []
    for program in PROGRAMS:
        result = subprocess.run(
            [sys.executable, str(ROOT / program)],
            check=True,
            text=True,
            capture_output=True,
        )
        print(result.stdout)
        full_output.append(result.stdout.strip())
    (ROOT / "output.txt").write_text("\n\n".join(full_output) + "\n", encoding="utf-8")
    print("Файл output.txt створено.")


if __name__ == "__main__":
    main()
