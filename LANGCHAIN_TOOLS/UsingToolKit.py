from langchain_community.tools import tool
from pydantic import BaseModel , Field
from typing import Type

@tool
def multiply(a: int , b:int )->int :
    """Multiply two numbers"""
    return a*b
a=input("Enter the value of a :  ")
b=input("Enter the value of b :  ")
result=multiply.invoke({"a":a,"b":b})
print(result)


@tool
def add(a:int , b: int)-> int :
    """add two numbers"""
    return a+b
a=input("Enter the value of a :  ")
b=input("Enter the value of b :  ")
result=add.invoke({"a":a,"b":b})
print(result)

class MathToolkit:
    def get_tools(self):
        return [multiply , add]
    
toolkit=MathToolkit()
tools=toolkit.get_tools()

for tool in tools:
    print(tool.name,"=>" , tool.description)    