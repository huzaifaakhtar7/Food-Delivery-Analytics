# 🍔 Food Delivery Analytics

**Zomato / Swiggy style Food Delivery Platform Analytics**

Clean • Database-Free • Ready to Run

A complete **Food Delivery Analytics** project built with pure **Python + Pandas**.  
No MySQL / database setup required — everything runs on CSV files.

---

## ✨ Features

- **KPI Dashboard** → Total orders, revenue, AOV, avg rating, cancellation rate
- **Cuisine-wise Revenue** analysis
- **Peak Ordering Hours**
- **Top Restaurants** ranking (by revenue)
- **City-wise Performance**
- **Payment Method** distribution
- **Delivery Partner** vehicle analysis
- **Monthly Orders & Revenue** trends
- Sample data generator (Faker)

---

## 🗂️ Project Structure

```
Food-Delivery-Analytics/
│
├── analysis.py              # Main analytics script (Pandas only)
├── generate_data.py         # Optional: regenerate sample data
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/                    # Input CSVs
│   ├── customers.csv
│   ├── restaurants.csv
│   ├── delivery_partners.csv
│   ├── orders.csv
│   └── order_items.csv
│
└── outputs/                 # Generated charts + reports
    ├── 01_cuisine_revenue.png
    ├── 02_peak_hours.png
    ├── 03_city_revenue.png
    ├── 04_payments.png
    ├── 05_monthly.png
    ├── kpis.csv
    └── top_restaurants.csv
```

---

## 🚀 Quick Start

### 1. Clone / Download
```bash
git clone <your-repo-url>
cd Food-Delivery-Analytics
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Analytics
```bash
python analysis.py
```

Charts and reports will be saved in the `outputs/` folder.

---

### Optional: Generate Fresh Data
```bash
python generate_data.py
```

---

## 📊 What You Get

| Analysis              | Description                              |
|-----------------------|------------------------------------------|
| KPIs                  | Orders, Revenue, AOV, Rating, Cancel %   |
| Cuisine Revenue       | Which cuisine makes the most money       |
| Peak Hours            | Busiest ordering times                   |
| Top Restaurants       | Best performing restaurants              |
| City Performance      | Revenue by city                          |
| Payment Methods       | UPI / Card / Cash / Wallet split         |
| Partner Vehicles      | Bike / Scooter / Cycle performance       |
| Monthly Trends        | Orders & Revenue over time               |

---

## 🛠️ Tech Stack

- Python 3.9+
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Faker (only for data generation)

**No database. No external services. Fully offline.**

---

## 📌 Notes

- All analysis is done using **Pandas** (no SQL / MySQL).
- Data is already included in `data/`.
- You can safely re-run `generate_data.py` anytime for new sample data.
- Perfect for portfolio / GitHub showcase.

---

## 📄 License

This project is open source and free to use for learning & portfolio purposes.
