from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True

# user = User(id=123, name="Shweta")

# print(user.id)
# print(user.name)
# print(user.is_active)
try:
    User(id="abc",name="Shweta")
except ValidationError as e:
    print(e)