from pymongo import MongoClient

# Connect to local MongoDB server
client = MongoClient("mongodb://localhost:27017/")

# Access database
db = client["Food_db"]

# Access collection
collection = db["products"]

print("Connected successfully!")
products = collection.find()

for product in collection.find():
    print("Product:", product["productName"])
    print("Ingredients:")
    
    for ing in product["ingredients"]:
        print(" -", ing)

    print("Nutrition:")
    for key, value in product["nutritionPerServing"].items():
        print(f"   {key} : {value}")

    print("--------------")