'''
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


status = "failed"

if status == "passed":
    print("OK")
elif status == "failed":
    print("Bug")
else:
    print("Not run")

'''
price_text = "$29.99"
price = float(price_text.replace("$", ""))

print(price, type(price))
print(price_text, type(price_text))
print(price_text == 29.99)

cart_count = 2
expected_cart_count = 1
print(cart_count, type(cart_count))
print("2" == cart_count)

if cart_count == 1:
    print("1 item")
elif cart_count != expected_cart_count:
    print(f"Cart count wrong: expected {expected_cart_count}, got {cart_count}")
elif cart_count == 0:
    print("empty")
else:
    print(f"{cart_count} items")