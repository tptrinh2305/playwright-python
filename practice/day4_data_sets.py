login_cases = [
    {
        "username": "standard_user",
        "password": "secret_sauce",
        "expected": "success"
    },
    {
        "username": "locked_out_user",
        "password": "secret_sauce",
        "expected": "success"
    },
    {
        "username": "problem_user",
        "password": "secret_sauce",
        "expected": "failed"
    }
]
for case in login_cases:
    print(f"{case['username']} -> {case['expected']}")

passed = 0
failed = 0
failed_tests = []
results = {
    "test_login": "passed",
    "test_logout": "passed",
    "test_problem": "failed"
}
for name, status in results.items():
    if status == "passed":
        passed += 1
    else:
        failed += 1
        failed_tests.append(name)

rate = passed / len(results) * 100
print(passed, failed, rate)
print(failed_tests)
print(f"{rate:.1f}%") # :.1f shows one digit after the decimal point.