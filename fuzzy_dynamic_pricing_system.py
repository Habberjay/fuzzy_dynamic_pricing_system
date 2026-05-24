import pandas as pd
import numpy as np

np.random.seed(42)

def generate_data(n=100000):
    categories = np.random.choice(
        ["Electronics", "Clothing", "Groceries", "Home", "Beauty", "Sports"],
        size=n,
        p=[0.15, 0.2, 0.25, 0.15, 0.15, 0.1]
    )

    base_price = np.round(np.random.uniform(20, 500, n), 2)
    cost = np.round(base_price * np.random.uniform(0.45, 0.75, n), 2)

    return pd.DataFrame({
        "product_id": [f"P{i:06d}" for i in range(1, n + 1)],
        "category": categories,
        "base_price": base_price,
        "cost": cost,
        "demand_score": np.round(np.random.uniform(0, 100, n), 2),
        "competitor_price": np.round(base_price * np.random.uniform(0.75, 1.25, n), 2),
        "stock_level": np.random.randint(0, 501, n),
        "days_since_restock": np.random.randint(0, 61, n),
        "seasonality_score": np.round(np.random.uniform(0, 100, n), 2),
        "customer_rating": np.round(np.random.uniform(2.5, 5.0, n), 2)
    })

def trimf(x, a, b, c):
    x = np.asarray(x, dtype=float)
    return np.maximum(np.minimum((x - a) / (b - a + 1e-9), (c - x) / (c - b + 1e-9)), 0)

def trapmf(x, a, b, c, d):
    x = np.asarray(x, dtype=float)
    return np.maximum(np.minimum(np.minimum((x - a) / (b - a + 1e-9), 1), (d - x) / (d - c + 1e-9)), 0)

def fuzzy_pricing(data):
    demand = data["demand_score"].values
    stock = data["stock_level"].values
    comp_ratio = (data["competitor_price"] / data["base_price"]).values
    season = data["seasonality_score"].values
    rating = data["customer_rating"].values

    demand_low = trapmf(demand, 0, 0, 25, 45)
    demand_medium = trimf(demand, 30, 50, 70)
    demand_high = trapmf(demand, 55, 75, 100, 100)

    stock_low = trapmf(stock, 0, 0, 70, 150)
    stock_medium = trimf(stock, 100, 250, 400)
    stock_high = trapmf(stock, 300, 420, 500, 500)

    comp_cheaper = trapmf(comp_ratio, 0.70, 0.70, 0.88, 0.98)
    comp_similar = trimf(comp_ratio, 0.90, 1.00, 1.10)
    comp_expensive = trapmf(comp_ratio, 1.02, 1.12, 1.30, 1.30)

    season_low = trapmf(season, 0, 0, 25, 45)
    season_high = trapmf(season, 55, 75, 100, 100)

    rating_good = trapmf(rating, 3.8, 4.2, 5.0, 5.0)

    decrease_large = np.maximum.reduce([
        np.minimum(demand_low, stock_high),
        np.minimum(comp_cheaper, demand_low),
        np.minimum(stock_high, season_low)
    ])

    decrease_small = np.maximum.reduce([
        np.minimum(demand_medium, stock_high),
        np.minimum(comp_cheaper, demand_medium),
        np.minimum(demand_low, stock_medium)
    ])

    no_change = np.maximum.reduce([
        np.minimum(demand_medium, stock_medium),
        comp_similar
    ])

    increase_small = np.maximum.reduce([
        np.minimum(demand_high, stock_medium),
        np.minimum(comp_expensive, demand_medium),
        np.minimum(season_high, demand_medium),
        np.minimum(rating_good, demand_medium)
    ])

    increase_large = np.maximum.reduce([
        np.minimum(demand_high, stock_low),
        np.minimum(comp_expensive, demand_high),
        np.minimum(season_high, demand_high),
        np.minimum(rating_good, np.minimum(demand_high, stock_low))
    ])

    output_values = np.array([-15, -7, 0, 8, 18], dtype=float)

    strengths = np.vstack([
        decrease_large,
        decrease_small,
        no_change,
        increase_small,
        increase_large
    ]).T

    weighted_sum = strengths @ output_values
    total_strength = strengths.sum(axis=1)

    price_change_pct = np.where(total_strength == 0, 0, weighted_sum / total_strength)
    price_change_pct = np.clip(price_change_pct, -20, 25)

    new_price = data["base_price"].values * (1 + price_change_pct / 100)
    min_price = data["cost"].values * 1.10
    new_price = np.maximum(new_price, min_price)

    decision = np.select(
        [
            price_change_pct <= -10,
            (price_change_pct > -10) & (price_change_pct < -2),
            (price_change_pct >= -2) & (price_change_pct <= 2),
            (price_change_pct > 2) & (price_change_pct < 12),
            price_change_pct >= 12
        ],
        [
            "Large Discount",
            "Small Discount",
            "Keep Price",
            "Small Increase",
            "Large Increase"
        ],
        default="Keep Price"
    )

    result = data.copy()
    result["competitor_ratio"] = np.round(comp_ratio, 3)
    result["price_change_pct"] = np.round(price_change_pct, 2)
    result["recommended_price"] = np.round(new_price, 2)
    result["pricing_decision"] = decision
    result["expected_profit_per_unit"] = np.round(result["recommended_price"] - result["cost"], 2)

    return result

if __name__ == "__main__":
    data = generate_data(100000)
    result = fuzzy_pricing(data)

    data.to_csv("retail_dynamic_pricing_100000.csv", index=False)
    result.to_csv("fuzzy_pricing_results_100000.csv", index=False)

    summary = result.groupby("pricing_decision").agg(
        count=("product_id", "count"),
        avg_base_price=("base_price", "mean"),
        avg_recommended_price=("recommended_price", "mean"),
        avg_price_change_pct=("price_change_pct", "mean"),
        avg_expected_profit_per_unit=("expected_profit_per_unit", "mean")
    ).round(2)

    print(summary)
    print("\nSaved:")
    print("retail_dynamic_pricing_100000.csv")
    print("fuzzy_pricing_results_100000.csv")
