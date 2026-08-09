"""
Generate realistic food delivery sample data (CSV).
Run this only if you want fresh data. Existing data/ files already work.
"""

import random
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
from faker import Faker

fake = Faker("en_IN")
Faker.seed(42)
np.random.seed(42)
random.seed(42)

OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)

CITIES = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Pune", "Kolkata"]
CUISINES = [
    "North Indian",
    "South Indian",
    "Chinese",
    "Italian",
    "Biryani",
    "Fast Food",
    "Desserts",
    "Healthy",
]
ITEMS = {
    "North Indian": ["Butter Chicken", "Dal Makhani", "Naan", "Paneer Tikka"],
    "South Indian": ["Masala Dosa", "Idli", "Vada", "Sambar"],
    "Chinese": ["Noodles", "Manchurian", "Fried Rice", "Spring Roll"],
    "Italian": ["Pizza", "Pasta", "Garlic Bread"],
    "Biryani": ["Chicken Biryani", "Mutton Biryani", "Veg Biryani"],
    "Fast Food": ["Burger", "Fries", "Wrap", "Sandwich"],
    "Desserts": ["Ice Cream", "Brownie", "Gulab Jamun"],
    "Healthy": ["Salad", "Smoothie", "Grilled Chicken"],
}
START = datetime(2024, 1, 1)
END = datetime(2025, 12, 31)


def main():
    print("Generating Food Delivery sample data...")

    # Customers
    customers = [
        {
            "customer_id": i,
            "name": fake.name(),
            "email": f"user{i}@food.com",
            "city": random.choice(CITIES),
            "registration_date": fake.date_between(
                START - timedelta(days=300), END - timedelta(days=20)
            ),
        }
        for i in range(1, 2501)
    ]
    pd.DataFrame(customers).to_csv(OUT / "customers.csv", index=False)

    # Restaurants
    restaurants = []
    for i in range(1, 301):
        cui = random.choice(CUISINES)
        restaurants.append(
            {
                "restaurant_id": i,
                "name": fake.company()
                + " "
                + random.choice(["Kitchen", "Cafe", "Dhaba", "Bites", "House"]),
                "cuisine": cui,
                "city": random.choice(CITIES),
                "rating": round(random.uniform(3.2, 4.9), 1),
                "avg_prep_time": random.randint(15, 45),
            }
        )
    pd.DataFrame(restaurants).to_csv(OUT / "restaurants.csv", index=False)

    # Delivery Partners
    partners = [
        {
            "partner_id": i,
            "name": fake.name(),
            "city": random.choice(CITIES),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "vehicle_type": np.random.choice(
                ["Bike", "Scooter", "Cycle"], p=[0.6, 0.3, 0.1]
            ),
        }
        for i in range(1, 601)
    ]
    pd.DataFrame(partners).to_csv(OUT / "delivery_partners.csv", index=False)

    # Orders + Order Items
    orders = []
    items = []
    oid = 1
    iid = 1

    for _ in range(18000):
        cid = random.randint(1, 2500)
        rid = random.randint(1, 300)
        pid = random.randint(1, 600)

        ot = START + timedelta(
            days=int(np.random.beta(1.6, 1.3) * 700),
            hours=random.randint(10, 22),
            minutes=random.randint(0, 59),
        )
        status = np.random.choice(
            ["Delivered", "Cancelled", "Preparing", "On the way"],
            p=[0.78, 0.12, 0.05, 0.05],
        )
        dt = (
            ot + timedelta(minutes=random.randint(25, 70))
            if status == "Delivered"
            else None
        )
        amt = round(random.uniform(150, 1200), 2)

        orders.append(
            {
                "order_id": oid,
                "customer_id": cid,
                "restaurant_id": rid,
                "partner_id": pid,
                "order_time": ot.strftime("%Y-%m-%d %H:%M:%S"),
                "delivery_time": dt.strftime("%Y-%m-%d %H:%M:%S") if dt else None,
                "status": status,
                "total_amount": amt,
                "delivery_fee": round(random.uniform(20, 60), 2),
                "rating": round(random.uniform(3.0, 5.0), 1)
                if status == "Delivered"
                else None,
                "payment_method": np.random.choice(
                    ["UPI", "Card", "Cash", "Wallet"], p=[0.5, 0.2, 0.15, 0.15]
                ),
            }
        )

        cui = restaurants[rid - 1]["cuisine"]
        for it in random.sample(ITEMS.get(cui, ["Meal"]), k=random.randint(1, 3)):
            items.append(
                {
                    "item_id": iid,
                    "order_id": oid,
                    "item_name": it,
                    "quantity": random.randint(1, 3),
                    "price": round(random.uniform(80, 400), 2),
                }
            )
            iid += 1
        oid += 1

    pd.DataFrame(orders).to_csv(OUT / "orders.csv", index=False)
    pd.DataFrame(items).to_csv(OUT / "order_items.csv", index=False)

    print("✅ Food Delivery data ready in data/")


if __name__ == "__main__":
    main()
