from pydantic import BaseModel, Field


class ParameterDefinition(BaseModel):
    parameter_type: str = Field(alias="type")


class FunctionDefinition(BaseModel):
    name: str
    description: str
    parameters: dict[str, ParameterDefinition]
    returns: ParameterDefinition
