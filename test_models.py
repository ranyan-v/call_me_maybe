from pydantic import BaseModel, Field, ValidationError


class ParameterDefinition(BaseModel):
    parameter_type: str = Field(alias="type")


class FunctionDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, ParameterDefinition]
    returns: ParameterDefinition


data = [
    {
        "name": "fn_add_numbers",
        "description": "Add two numbers together and return their sum.",
        "parameters": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "returns": {
          "type": "number"
        }
    },
    {
        "name": "fn_greet",
        "description": "Generate a greeting message for a person by name.",
        "parameters": {
          "name": {
            "type": "string"
          }
        },
        "returns": {
          "type": "string"
        }
  }
]

valid_functions = []
for ft in data:
    try:
        function = FunctionDefinition.model_validate(ft)
        print("Valid function")
        valid_functions.append(function)

    except ValidationError:
        print("Invalid function")

print(valid_functions)

