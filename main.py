from fastapi import FastAPI, Response, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

@app.get("/")
def welcome():
  return {"msg":"welcome to TheMeals", 'status': 'ok'}

@app.get("/health")
def status():
  status_code = 200
  return {"status_code":status_code, 'is_ok': True}

# MEALTS DICT

meals = [
  {
    "id": "MEAL-001",
    "name": "Smoky Jollof Rice & Grilled Chicken",
    "description": "Classic Nigerian party jollof rice served with spiced grilled chicken and fried plantain.",
    "price": 3500,
    "category": "local",
    "is_available": True
  },
  {
    "id": "MEAL-002",
    "name": "Pounded Yam & Egusi Soup",
    "description": "Smooth pounded yam served with rich melon seed soup, assorted meat, and stockfish.",
    "price": 4500,
    "category": "local",
    "is_available": True
  },
  {
    "id": "MEAL-003",
    "name": "Creamy Chicken Alfredo Pasta",
    "description": "Fettuccine pasta tossed in a rich parmesan garlic cream sauce with tender chicken strips.",
    "price": 6200,
    "category": "continental",
    "is_available": True
  },
  {
    "id": "MEAL-004",
    "name": "Beef Meat Pie & Zobo Drink",
    "description": "Flaky golden pastry filled with seasoned minced beef and potatoes, paired with chilled hibiscus drink.",
    "price": 1800,
    "category": "snacks",
    "is_available": True
  },
  {
    "id": "MEAL-005",
    "name": "Grilled Croaker Fish & Chips",
    "description": "Whole spiced croaker fish grilled to perfection, served with crispy potato fries and pepper sauce.",
    "price": 7500,
    "category": "continental",
    "is_available": False
  }
]

# ORDERS DICT

orders = [
  {
    "order_id": "ORD-1001",
    "customer": {
      "name": "Adewale Ogunleye",
      "phone": "+2348031234567",
      "email": "adewale.ogunleye@example.com"
    },
    "delivery_address": {
      "street": "14 Quarry Road, Ibara", 
      "city": "Abeokuta", 
      "state": "Ogun State"
    },
    "items": [
      {
        "meal_id": "MEAL-001",
        "quantity": 2
      }
    ],
    "total_amount": 7000,
    "payment_method": "bank transfer",
    "status": "completed"
  },
  {
    "order_id": "ORD-1002",
    "customer": {
      "name": "Chidinma Okafor",
      "phone": "+2348129876543",
      "email": "chidinma.o@example.com"
    },
    "delivery_address": {
      "street": "Plot 8, Lalubu Street, Oke-Ilewo", 
      "city": "Abeokuta", 
      "state": "Ogun State"
    },
    "items": [
      {
        "meal_id": "MEAL-002",
        "quantity": 1
      },
      {
        "meal_id": "MEAL-004",
        "quantity": 1
      }
    ],
    "total_amount": 6300,
    "payment_method": "cash",
    "status": "processing"
  },
  {
    "order_id": "ORD-1003",
    "customer": {
      "name": "Tunde Bakare",
      "phone": "+2347065554433",
      "email": "tunde.bakare@example.com"
    },
    "delivery_address": " Abeokuta",
    "delivery_address": {
      "street": "22 Idi-Aba Road, Opposite FMC", 
      "city": "Abeokuta", 
      "state": "Ogun State"
    },
    "items": [
      {
        "meal_id": "MEAL-003",
        "quantity": 1
      }
    ],
    "total_amount": 6200,
    "payment_method": "card",
    "status": "pending"
  },
  {
    "order_id": "ORD-1004",
    "customer": {
      "name": "Zainab Musa",
      "phone": "+2349091112233",
      "email": "zainab.musa@example.com"
    },
    "delivery_address": {
      "street": "5 Kobape Road, GRA", 
      "city": "Abeokuta", 
      "state": "Ogun state"
    },"items": [
      {
        "meal_id": "MEAL-004",
        "quantity": 3
      }
    ],
    "total_amount": 5400,
    "payment_method": "bank transfer",
    "status": "completed"
  },
  {
    "order_id": "ORD-1005",
    "customer": {
      "name": "Femi Babalola",
      "phone": "+2348057778899",
      "email": "femi.babs@example.com"
    },
    "delivery_address": {
      "street": "19 Adigbe Road, Obada-Oko,", 
      "city": "Abeokuta", 
      "state": "Ogun state"
    },
    "items": [
      {
        "meal_id": "MEAL-003",
        "quantity": 1
      }
    ],
    "total_amount": 6200,
    "payment_method": "cash",
    "status": "cancelled"
  }
]

# PYDANTIC

# - Meal creation and update models.
# - Customer information model.
# - Delivery address model.
# - Ordered meal model.
# - Order creation and update models.
# - Order response model.

# - Meal names must contain at least 2 characters.
# - Meal prices must be greater than zero.
# - Meal descriptions should not be empty.
# - Meal availability must be a boolean.
# - Customer names must not be empty.
# - Customer email addresses must be valid.
# - Ordered meal quantities must be greater than zero.


class MealCreate(BaseModel):
  id: Optional[str] = None
  name: str = Field(min_length=2)
  description: str = Field(min_length=2)
  price: int = Field(gt=0)
  category: str
  is_available: bool

class MealUpdate(BaseModel):
  id: Optional[str] = None
  name: Optional[str] = None
  description: Optional[str] = None
  price: Optional[int] = None
  category: Optional[str] = None
  is_available: Optional[bool] = None

class Customer(BaseModel):
  name: str = Field(min_length=2)
  email: str = Field()
  phone: str = Field(gt=0)

class DeliverAddress(BaseModel):
  street: str
  city: str
  state: str

class OrderedMeal(BaseModel):
  meal_id: str
  quantity: int

class OrderCreate(BaseModel):
  order_id: Optional[str] = None
  customer: Customer
  delivery_address: DeliverAddress
  item: list[OrderedMeal]
  total_amount: int
  payment_method: str
  status: str

class OrderUpdate(BaseModel):
  order_id: Optional[str] = None
  customer: Optional[Customer] = None
  delivery_address: Optional[DeliverAddress] = None
  item: Optional[list[OrderedMeal]] = None
  total_amount: Optional[int] = None
  payment_method: Optional[str] = None
  status: Optional[str] = None
  
# MEALS

@app.get("/meals")
def get_meals(category:Optional[str] = None, available:Optional[bool] = None, name:Optional[str] = None):
  if category:
    result = [m for m in meals if m['category'] == category]
    return result

  if available is not None:
      result = [m for m in meals if m['is_available'] == available]
      return result

  if name:
      result = [m for m in meals if m['name'] == name]
      return result
  
  return meals


# @app.get("/meals/category")
# def get_meals_by_category(category:Optional[str] = None):
#   for meal in meals:
#       if meal["category"] == category:
#           return meal
#   return meals


# @app.get("/meals/available")
# def is_available(available:Optional[bool]):
#   if available:
#     result = [m for m in meals if m['is_available'] == available]
#     return result
#   return meals

# @app.get("/meals/name")
# def search(name:Optional[str] = None):
#   for meal in meals:
#       if meal["name"] == name:
#           return meal
#   return meals



@app.get("/meals/{meal_id}")
def is_available(meal_id:str):
  for meal in meals:
      if meal["id"] == meal_id:
          return meal


@app.post("/meals", status_code = 201)
def add_meal(meal:MealCreate):
  meal = meal.model_dump()
  meal["id"] =  f"MEAL-00{meals[-1]["id"][-1]+1}"
  meals.append(meal)
  return meal



@app.put("/meals/{meal_id}")
def update_meal(meal_id:int, updated_meal:MealUpdate):
  updated_meal = updated_meal.model_dump()
  for i, meal in enumerate(meals):
    if meal_id == meal["id"]:
      updated_meal["id"] = meal_id
      meals[i] = updated_meal
      return meals[i]
  raise HTTPException(status_code = 404, details = f"{meal_id} not found")

@app.delete("/meals/{meal_id}", status_code = 204)
def delete_meal(meal_id:int):
  for i, meal in enumerate(meals):
    if meal_id == meal["id"]:
      meals.pop(i)
      return meal
  raise HTTPException(status_code = 404, details = f"{meal_id} not found")
  
# ORDERS

@app.get("/orders")
def get_orders(status:Optional[str] = None, email:Optional[str] = None):
  if status:
    result = [ord for ord in orders if ord['status'] == status]
    return result

  if email:
    result = [ord for ord in orders if ord['customer']['email'] == email]
    return result

  return orders

# @app.get("/orders/status")
# def get_order_by_status(status:Optional[str] = None):
#   for order in orders:
#       if order["status"] == status:
#           return order
#   return orders

# @app.get("/orders/email")
# def customer_email(email:Optional[str] = None):
#   for order in orders:
#       if order["customer"]["email"] == email:
#           return order
#   return orders

@app.get("/orders/{order_id}")
def get_order_by_id(order_id:str):
  for order in orders:
    if order_id == order["order_id"]:
      return order
  raise HTTPException(status_code = 404, details = f"{order_id} not found")

@app.post("/orders", status_code = 201)
def place_order(order:dict):
  order["id"] = f"ORD-{int(orders[-1]["order_id"][-3])+1}"
  orders.append(order)
  return order

@app.put("/orders/{order_id}")
def update_order(order_id:int, updated_order:dict):
  for i, order in enumerate(orders):
    if order_id == order["order_id"]:
      updated_order["id"] = order_id
      orders[i] = updated_order
      return orders[i]
  raise HTTPException(status_code = 404, details = f"{order_id} not found")

@app.delete("/orders/{order_id}", status_code = 204)
def delete_order(order_id:int):
  for i, order in enumerate(orders):
    if order_id == order["order_id"]:
      orders.pop(i)
      return order
  raise HTTPException(status_code = 404, details = f"{order_id} not found")
  