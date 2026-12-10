import json
from pydantic import BaseModel, Field, ValidationError
from src.data_loader import load_function_definitions


class ParameterDefinition(BaseModel):
    parameter_type: str = Field(alias="type")


class FunctionDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, ParameterDefinition]
    returns: ParameterDefinition


print(load_function_definitions("data/input/functions_definition.json"))


