import json

with open("data/input/function_calling_tests.json") as tests_file:
    data = json.load(tests_file)

print(data)
print(type(data))
print()


for test_case in data:
    print(test_case["prompt"])
