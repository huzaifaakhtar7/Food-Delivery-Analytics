"""
Food Delivery Analytics
Pure Pandas version — No database required
"""

import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

warnings.filterwarnings("ignore")
plt.style.use("seaborn-v0_8-whitegrid")

DATA = Path(__file__).parent / "data"
OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)


def load_data():
    customers = pd.read_csv(DATA / "customers.csv", parse_dates=["registration_date"])
    restaurants = pd.read_csv(DATA / "restaurants.csv")
    partners = pd.read_csv(DATA / "delivery_partners.csv")
    orders = pd.read_csv(
        DATA / "orders.csv", parse_dates=["order_time", "delivery_time"]
    )
    order_items = pd.read_csv(DATA / "order_items.csv")
    return customers, restaurants, partners, orders, order_items


def save_fig(name: str):
    plt.tight_layout()
    plt.savefig(OUT / f"{name}.png", dpi=140, bbox_inches="tight")
    plt.close()
    print(f"  📊 {name}.png")


def main():
    print("🚀 Food Delivery Analytics (Pandas)")
    customers, restaurants, partners, orders, order_items = load_data()

    delivered = orders[orders["status"] == "Delivered"].copy()
    merged = orders.merge(
        restaurants[["restaurant_id", "cuisine", "name", "city"]], on="restaurant_id"
    )
    delivered_m = merged[merged["status"] == "Delivered"].copy()

    # ---------- KPIs ----------
    print("\n=== KPIs ===")
    total_orders = len(orders)
    delivered_count = len(delivered)
    revenue = round(delivered["total_amount"].sum(), 2)
    aov = round(delivered["total_amount"].mean(), 2)
    avg_rating = round(delivered["rating"].mean(), 2)
    cancel_rate = round(
        (orders["status"] == "Cancelled").sum() * 100.0 / total_orders, 2
    )

    kpis = pd.DataFrame(
        {
            "total_orders": [total_orders],
            "delivered": [delivered_count],
            "revenue": [revenue],
            "aov": [aov],
            "avg_rating": [avg_rating],
            "cancel_rate": [cancel_rate],
        }
    )
    print(kpis.T)
    kpis.to_csv(OUT / "kpis.csv", index=False)

    # ---------- Cuisine Performance ----------
    print("\n=== Cuisine Performance ===")
    cui = (
        delivered_m.groupby("cuisine")
        .agg(
            orders=("order_id", "count"),
            revenue=("total_amount", "sum"),
            avg_rating=("rating", "mean"),
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
    )
    cui["revenue"] = cui["revenue"].round(2)
    cui["avg_rating"] = cui["avg_rating"].round(2)
    print(cui.to_string(index=False))

    plt.figure(figsize=(10, 5))
    sns.barplot(data=cui, x="cuisine", y="revenue", palette="Set2")
    plt.xticks(rotation=30)
    plt.title("Revenue by Cuisine")
    plt.ylabel("Revenue")
    save_fig("01_cuisine_revenue")

    # ---------- Peak Hours ----------
    print("\n=== Peak Hours ===")
    orders["hour"] = orders["order_time"].dt.hour
    hr = orders.groupby("hour").size().reset_index(name="orders").sort_values("hour")

    plt.figure(figsize=(11, 4))
    sns.barplot(data=hr, x="hour", y="orders", palette="Blues_d")
    plt.title("Orders by Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Orders")
    save_fig("02_peak_hours")

    # ---------- Top Restaurants ----------
    print("\n=== Top Restaurants ===")
    top = (
        delivered_m.groupby(["restaurant_id", "name", "cuisine", "city"])
        .agg(
            orders=("order_id", "count"),
            revenue=("total_amount", "sum"),
            rating=("rating", "mean"),
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
        .head(12)
    )
    top["revenue"] = top["revenue"].round(2)
    top["rating"] = top["rating"].round(2)
    top = top[["name", "cuisine", "city", "orders", "revenue", "rating"]]
    print(top.to_string(index=False))
    top.to_csv(OUT / "top_restaurants.csv", index=False)

    # ---------- City Performance ----------
    print("\n=== City Performance ===")
    city = (
        delivered_m.groupby("city")
        .agg(orders=("order_id", "count"), revenue=("total_amount", "sum"))
        .reset_index()
        .sort_values("revenue", ascending=False)
    )
    city["revenue"] = city["revenue"].round(2)

    plt.figure(figsize=(9, 5))
    sns.barplot(data=city, x="city", y="revenue", palette="coolwarm")
    plt.title("Revenue by City")
    plt.ylabel("Revenue")
    save_fig("03_city_revenue")

    # ---------- Payment Methods ----------
    print("\n=== Payment Methods ===")
    pay = orders["payment_method"].value_counts().reset_index()
    pay.columns = ["payment_method", "cnt"]

    plt.figure(figsize=(7, 5))
    plt.pie(
        pay["cnt"],
        labels=pay["payment_method"],
        autopct="%1.1f%%",
        startangle=90,
    )
    plt.title("Payment Methods")
    save_fig("04_payments")

    # ---------- Delivery Partner Stats ----------
    print("\n=== Delivery Partner Stats ===")
    part = (
        delivered.merge(
            partners[["partner_id", "vehicle_type", "rating"]],
            on="partner_id",
            suffixes=("", "_partner"),
        )
        .groupby("vehicle_type")
        .agg(
            deliveries=("order_id", "count"),
            avg_rating=("rating_partner", "mean"),
        )
        .reset_index()
    )
    part["avg_rating"] = part["avg_rating"].round(2)
    print(part.to_string(index=False))

    # ---------- Monthly Trend ----------
    print("\n=== Monthly Trend ===")
    orders["month"] = orders["order_time"].dt.to_period("M").astype(str)
    mon_orders = orders.groupby("month").size().reset_index(name="orders")
    mon_rev = (
        delivered.assign(month=delivered["order_time"].dt.to_period("M").astype(str))
        .groupby("month")["total_amount"]
        .sum()
        .reset_index(name="revenue")
    )
    mon = mon_orders.merge(mon_rev, on="month", how="left").fillna(0)
    mon = mon.sort_values("month")
    mon["revenue"] = mon["revenue"].round(2)

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(mon["month"], mon["orders"], alpha=0.7, label="Orders")
    ax2 = ax.twinx()
    ax2.plot(mon["month"], mon["revenue"], color="red", marker="o", label="Revenue")
    ax.tick_params(axis="x", rotation=45)
    ax.set_title("Monthly Orders & Revenue")
    ax.set_ylabel("Orders")
    ax2.set_ylabel("Revenue")
    save_fig("05_monthly")

    print(f"\n✅ Done → outputs/ folder")


if __name__ == "__main__":
    main()
