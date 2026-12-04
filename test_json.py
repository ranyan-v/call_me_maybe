import json

with open("data/input/function_calling_tests.json") as prompt_file:
    prompts = json.load(prompt_file)

print(prompts)
print(type(prompts))
print()

for msg in prompts:
    print(msg["prompt"])

with open("data/input/functions_definition.json") as function_file:
    functions = json.load(function_file)

print(functions)
print(type(functions))
print()

for function in functions:
    print(function["name"])
    print(function["parameters"])