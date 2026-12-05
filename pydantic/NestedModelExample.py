from pydantic import BaseModel

class Address(BaseModel):
    city: str
    zip

class Customer(BaseModel):
    name: str
    address: Address
    
data = {
    "name": "Shweta",
    "address": { "city": "New York","zip": "10001"}
}
customer = Customer(**data)
print(customer.address.city)  # Output: New York