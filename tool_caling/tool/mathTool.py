
from agents import function_tool


@function_tool(name_override="add_two_numbers", description_override="Add two numbers. Input format: '3 5' => Output: 8")
def add_numbers(input: str) -> str:
    print("tool pass")
    try:
        a, b = map(float, input.split())
        return str(a + b)
    except:
        return "Please provide two numbers like: 3 5"

