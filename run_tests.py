import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CASES = [
    ("test_case_1.py", "reflection_comparison.png"),
    ("test_case_2.py", "reflection_category_comparison.png"),
]


def run_case(script, png):
    script_path = os.path.join(BASE_DIR, script)
    png_path = os.path.join(BASE_DIR, png)

    # remove old output so a PASS can't come from a previous run
    if os.path.exists(png_path):
        os.remove(png_path)

    print(f"--- {script} ---")
    try:
        result = subprocess.run(
            [sys.executable, script_path],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            timeout=600,
        )
    except subprocess.TimeoutExpired:
        print(f"FAIL  {script}: timed out after 600s")
        return False

    if result.returncode != 0:
        print(f"FAIL  {script}: exited with code {result.returncode}")
        tail = (result.stderr or result.stdout or "").strip().splitlines()
        for line in tail[-5:]:
            print(f"      {line}")
        return False

    if not os.path.exists(png_path):
        print(f"FAIL  {script}: finished but {png} was not created")
        return False

    size = os.path.getsize(png_path)
    if size == 0:
        print(f"FAIL  {script}: {png} is empty")
        return False

    print(f"PASS  {script} ({png}, {size} bytes)")
    return True


def main():
    failed = [name for name, png in CASES if not run_case(name, png)]
    print()
    if failed:
        print(f"{len(failed)} case(s) failed: {', '.join(failed)}")
        sys.exit(1)
    print("All smoke checks passed.")


if __name__ == "__main__":
    main()