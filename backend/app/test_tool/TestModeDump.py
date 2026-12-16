from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str

item = User(id=1, name="张三")
# 将user对象转换为字典
dict1=item.model_dump()
print(dict1)