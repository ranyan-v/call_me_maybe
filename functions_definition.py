import json

with open("data/input/functions_definition.json") as definition:
    data = json.load(definition)

function_names = []

for function in data:
    #print(f"Function: {function['name']}")
    #print(f"Parameters: {function['parameters']}")
    #print(f"Returns: {function['returns']}")
    #print()

    function_names.append(function['name'])
    print(function_names)


