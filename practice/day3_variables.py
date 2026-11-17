# create variables
name = "TC01"
priority_level = 2
pass_rate = 87.5
is_done = True

print(name, type(name))
print(priority_level, type(priority_level))
print(pass_rate, type(pass_rate))
print(is_done, type(is_done))


# f-string: put f before the quotes, variables go inside { }
print(f"{name} has priority {priority_level} with rate {pass_rate}")


status = "don't know"

if status == "passed":
    print("Passed")
elif status == "failed":
    print("Failed")
else:
    print("N/A")