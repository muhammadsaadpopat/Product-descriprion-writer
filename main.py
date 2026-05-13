from agent import generate_product_copy

product_name = input("Product name: ")
features = input("Key features: ")
audience = input("Target audience: ")
platform = input("Platform: ")
brand_name = input("Brand name: ")

print("\n--- Generating Copy ---\n")

result = generate_product_copy(product_name, features, audience, brand_name, platform)

print(result)