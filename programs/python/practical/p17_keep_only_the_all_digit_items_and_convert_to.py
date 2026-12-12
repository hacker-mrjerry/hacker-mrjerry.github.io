# Program 17: Keep only the all-digit items and convert to integers
input_list = ['hello', 'm', '44', 'welcome99', '360']
result = [int(item) for item in input_list if item.isdigit()]
print(result)
