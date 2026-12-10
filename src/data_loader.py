import json
from pydantic import ValidationError
from .models import FunctionDefinition


def load_function_definitions(file_path: str) -> list[FunctionDefinition]:
    # File-level validation
    # whether the input file can be accessed and parsed
    try:
        with open(file_path) as function_file:
            functions = json.load(function_file)
    except FileNotFoundError as ferror:
        print(f"File missing: {ferror}")
        raise SystemExit(1)

    except PermissionError as perror:
        print(f"No permission: {perror}")
        raise SystemExit(1)

    except json.JSONDecodeError as derror:
        print(f"Decode error: {derror}")
        raise SystemExit(1)

    # Data-level validation
    # whether its contents match the expected schema
    valid_functions = []
    for ft in functions:
        try:
            # model_validate() validates raw data against a Pydantic model
            # and returns a model instance.
            function = FunctionDefinition.model_validate(ft)
            # print("Valid function")
            valid_functions.append(function)

        except ValidationError as error:
            print(f"Invalid function: {error}")

    return valid_functions
