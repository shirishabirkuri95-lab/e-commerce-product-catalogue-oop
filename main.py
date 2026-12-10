# Day 14 Task 1 - OOP Library Management System
# E-commerce Product Catalogue - 10000 Records
# Author: Shirisha Birkuri

import json
import csv
import time
import random
import os

# Base Class
class Product:
    def __init__(self, id, name, category, brand, price, stock, rating):
        self.id = id
        self.name = name
        self.category = category
        self.brand = brand
        self.price = price
        self.stock = stock
        self.rating = rating

    def display(self):
        return f"{self.id} | {self.name} | {self.category} | Rs.{self.price} | Stock:{self.stock} | Rating:{self.rating}"

    def get_discount_price(self):
        return self.price

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "brand": self.brand,
            "price": self.price,
            "stock": self.stock,
            "rating": self.rating
        }

# Child Classes - Inheritance + Polymorphism
class Electronics(Product):
    def get_discount_price(self):
        return round(self.price * 0.90, 2)  # 10% off

class Books(Product):
    def get_discount_price(self):
        return round(self.price * 0.85, 2)  # 15% off

class Fashion(Product):
    def get_discount_price(self):
        return round(self.price * 0.80, 2)  # 20% off

class Home(Product):
    def get_discount_price(self):
        return round(self.price * 0.95, 2)  # 5% off

# Catalogue Manager Class
class Catalogue:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        # Input Check
        if product.price < 0 or product.stock < 0:
            raise ValueError("Price / Stock cannot be negative")
        self.products.append(product)

    def filter_in_stock(self):
        return [p for p in self.products if p.stock > 0]

    def filter_price_below(self, amount):
        return [p for p in self.products if p.price < amount]

    def filter_top_electronics(self):
        return [p for p in self.products if p.category == "Electronics" and p.rating >= 4]

    def category_count(self):
        count = {}
        for p in self.products:
            count[p.category] = count.get(p.category, 0) + 1
        return count

# Main Function
def main():
    start = time.time()
    catalogue = Catalogue()

    categories = ["Electronics", "Books", "Fashion", "Home"]
    brands = ["Samsung", "Nike", "Penguin", "IKEA", "Apple", "Puma"]
    class_map = {"Electronics": Electronics, "Books": Books, "Fashion": Fashion, "Home": Home}

    # Generate 10000 Records
    for i in range(1, 10001):
        cat = random.choice(categories)
        cls = class_map[cat]
        p = cls(
            id=i,
            name=f"{cat} Product {i}",
            category=cat,
            brand=random.choice(brands),
            price=round(random.uniform(100, 5000), 2),
            stock=random.randint(0, 100),
            rating=round(random.uniform(1, 5), 1)
        )
        catalogue.add_product(p)

    # Filtering
    in_stock = catalogue.filter_in_stock()
    cheap = catalogue.filter_price_below(1000)
    top_elec = catalogue.filter_top_electronics()
    cat_count = catalogue.category_count()

    end = time.time()
    total_time = round(end - start, 2)

    # Save Files
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    with open("data/products.json", "w") as f:
        json.dump([p.to_dict() for p in catalogue.products], f, indent=2)

    with open("data/products.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id","name","category","brand","price","stock","rating"])
        writer.writeheader()
        for p in catalogue.products:
            writer.writerow(p.to_dict())

    with open("output/summary_audit.txt", "w") as f:
        f.write("E-commerce Product Catalogue - Day 14 OOP Summary\n")
        f.write(f"Total Products: {len(catalogue.products)}\n")
        f.write(f"In-Stock: {len(in_stock)}\n")
        f.write(f"Price < 1000: {len(cheap)}\n")
        f.write(f"Top Electronics 4+ Rating: {len(top_elec)}\n")
        f.write(f"Category Count: {cat_count}\n")
        f.write(f"Time Taken: {total_time} seconds\n")

    print(f"Total Products: {len(catalogue.products)}")
    print(f"In-Stock: {len(in_stock)}")
    print(f"Price < 1000: {len(cheap)}")
    print(f"Top Electronics: {len(top_elec)}")
    print(f"Category Count: {cat_count}")
    print(f"Time Taken: {total_time} seconds")
    print("Files Saved: data/products.json, data/products.csv, output/summary_audit.txt")

if __name__ == "__main__":
    main()
