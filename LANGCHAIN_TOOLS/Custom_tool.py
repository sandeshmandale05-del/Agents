from langchain_community.tools import tool


@tool
def multiply(a: int , b:int)-> int:
    """ multiply two numbers"""
    return a*b
a=input("enter the value of a")
b=input("enter the value of b")
result=multiply.invoke({"a":a, "b":b})

print(result)

print(multiply.name)
print(multiply.description)
print(multiply.args)
print(multiply.args_schema.model_json_schema())


# step 1 = create a function
# step 2 = add a type hint    -> int , float , etc
# step 3 = add tool decorator    -> @tool