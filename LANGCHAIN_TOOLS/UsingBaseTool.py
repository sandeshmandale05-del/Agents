from langchain_community.tools import BaseTool     #Using basetool-class 
from typing import Type
from pydantic import BaseModel , Field

class multiply_input(BaseModel):
    a:int =Field(... , description="the first number to add")
    b: int =Field(..., description="the second number to add")
    
class Multiplytool(BaseTool):
    name:str="Multiply"
    description:str="Multiply two numbers"
    
    args_schema: Type[BaseModel]=multiply_input 
    
    def _run(self, a:int , b:int )->int :
        return a*b       

Multiply_tool=Multiplytool()
print(Multiply_tool.invoke({"a":3 , "b":5}))
