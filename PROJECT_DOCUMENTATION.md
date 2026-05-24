# Retail Dynamic Pricing with Fuzzy Logic

## 1. Project Overview

### What this system is
This project is a Python-based simulation of a retail dynamic pricing system. It generates retail product data, applies fuzzy logic rules, and produces recommended price adjustments for each product.

### What problem it solves
Retail pricing decisions are often affected by uncertain conditions such as:
- changing customer demand
- competitor prices
- available stock

In many real cases, these inputs are not strictly "high" or "low" in a binary way. This project handles that uncertainty and converts it into practical pricing recommendations.

### Why fuzzy logic is suitable
Fuzzy logic is useful when business inputs are vague or gradual. Instead of hard thresholds (for example, "if demand > 70 then increase price"), fuzzy logic allows partial membership in categories like low, medium, and high. This better matches real-world retail decision making.

### Expected output/result
After running the script, you get:
- a generated dataset with 100,000 product rows
- a results dataset with fuzzy pricing decisions and recommended prices
- a printed summary grouped by pricing decision categories

---

## 2. Problem Background

### Retail dynamic pricing problem
Dynamic pricing means changing product prices based on market conditions. Retailers aim to balance:
- sales volume
- competitiveness
- inventory movement
- profit margins

### Why fixed pricing is limited
Fixed pricing rules are rigid. They can fail when market conditions shift quickly, such as:
- demand suddenly increasing
- competitors dropping prices
- stock becoming too high or too low

A static rule system may either miss revenue opportunities or reduce competitiveness.

### Role of key factors
This project uses three main pricing signals:
- demand score: indicates customer interest level
- competitor pricing: compared to base price through a ratio
- stock level: indicates inventory pressure

It also includes seasonality and customer rating in the fuzzy rule base to improve decision quality.

---

## 3. How Fuzzy Logic Is Used

### Fuzzy inputs used in the system
The fuzzy pricing engine uses these inputs from the dataset:
- demand_score
- stock_level
- competitor_price and base_price (converted to competitor_ratio)
- seasonality_score
- customer_rating

### Fuzzy output/pricing decision
The model computes a percentage price change and maps it to a decision label:
- Large Discount
- Small Discount
- Keep Price
- Small Increase
- Large Increase

### Fuzzy sets (low, medium, high)
The code defines fuzzy membership functions using:
- trapezoidal membership (`trapmf`)
- triangular membership (`trimf`)

Examples:
- demand has low, medium, and high fuzzy sets
- stock has low, medium, and high fuzzy sets
- competitor ratio has cheaper, similar, and expensive fuzzy sets

So an item can be partly medium demand and partly high demand at the same time.

### Fuzzy rules in simple terms
The rule groups are:
- decrease_large: for cases like low demand + high stock
- decrease_small: for moderate cases needing slight reduction
- no_change: stable demand/stock or similar competitor pricing
- increase_small: moderate positive signals for raising price
- increase_large: strong signals like high demand + low stock

### How vague inputs become a final adjustment
The process is:
1. compute membership strengths for each fuzzy set
2. combine them with rule logic (`min` and `max` operations)
3. assign each rule group an output value in percent:
   - -15, -7, 0, 8, 18
4. calculate a weighted average of rule strengths
5. clip final change to [-20%, 25%]
6. enforce a minimum recommended price of cost * 1.10

This gives both a numeric recommendation (`price_change_pct`, `recommended_price`) and a business-friendly decision label.

---

## 4. Dataset Explanation

### What the generated dataset contains
The generated dataset file is:
- `retail_dynamic_pricing_100000.csv`

It contains synthetic product-level data for pricing simulation.

### Why 100,000 rows are created
Using 100,000 rows helps:
- test performance at scale
- observe pricing behavior across many product scenarios
- produce stable summary statistics

### Meaning of main columns
Important columns include:
- product_id: unique product code (for example, P000001)
- category: product category (Electronics, Clothing, etc.)
- base_price: original selling price
- cost: product cost
- demand_score: simulated demand indicator (0-100)
- competitor_price: competitor selling price
- stock_level: available inventory units
- days_since_restock: time since restock
- seasonality_score: seasonal demand indicator (0-100)
- customer_rating: product rating (2.5-5.0)

### How data is used by fuzzy logic
The fuzzy engine reads the generated data and computes:
- competitor_ratio
- price_change_pct
- recommended_price
- pricing_decision
- expected_profit_per_unit

These are saved to:
- `fuzzy_pricing_results_100000.csv`

---

## 5. Code/File Explanation

### Important files in this project
- `fuzzy_dynamic_pricing_system.py`: main script that generates data, applies fuzzy logic, saves outputs, and prints summary
- `retail_dynamic_pricing_100000.csv`: generated input dataset (100,000 rows)
- `fuzzy_pricing_results_100000.csv`: pricing recommendations produced by fuzzy logic
- `summary.txt`: sample summary output grouped by pricing decision

### Main flow of the program
1. generate synthetic product data (`generate_data`)
2. run fuzzy pricing engine (`fuzzy_pricing`)
3. write input dataset CSV
4. write results CSV
5. print grouped summary metrics to console

### Major functions/sections (beginner-friendly)
- `generate_data(n=100000)`
  Creates random but structured product data with realistic ranges.

- `trimf(x, a, b, c)`
  Triangular membership function used to calculate fuzzy membership values.

- `trapmf(x, a, b, c, d)`
  Trapezoidal membership function used for fuzzy sets with flat top ranges.

- `fuzzy_pricing(data)`
  Core logic:
  - computes fuzzy memberships
  - applies fuzzy rules
  - computes weighted price adjustment
  - applies guardrails (clipping and minimum margin)
  - returns enriched result table

- `if __name__ == "__main__":`
  Entry point that executes the full pipeline end to end.

---

## 6. How to Run the Project

### Required dependencies
- Python 3.x
- pandas
- numpy

### Install dependencies
Run in the project folder:

```bash
pip install pandas numpy
```

### Run the program
In the same folder as `fuzzy_dynamic_pricing_system.py`, run:

```bash
python fuzzy_dynamic_pricing_system.py
```

### What to expect after running
- Console output: summary table grouped by pricing decision
- New or updated files:
  - `retail_dynamic_pricing_100000.csv`
  - `fuzzy_pricing_results_100000.csv`

### Common errors and fixes
- Error: `ModuleNotFoundError: No module named 'pandas'`
  Fix:
  ```bash
  pip install pandas
  ```

- Error: `ModuleNotFoundError: No module named 'numpy'`
  Fix:
  ```bash
  pip install numpy
  ```

- If `pip` targets a different Python version, use:
  ```bash
  python -m pip install pandas numpy
  ```

### Option B — Use the prebuilt Windows executable (recommended for teachers)

A single-file Windows executable has been built and bundled with its Python dependencies. Your teacher can run the program on Windows without installing Python, pandas, or numpy.

- Location: `fuzzy_dynamic_pricing_system.exe` (project root)
- To run: double-click the `fuzzy_dynamic_pricing_system.exe` file or run from PowerShell/CMD:

```powershell
cd "C:\Users\User\Downloads\fuzzy_dynamic_pricing_system"
./fuzzy_dynamic_pricing_system.exe
```

Notes:
- The executable is Windows-only (built with PyInstaller on Windows). It bundles the runtime and libraries, so no `pip` installs are needed to run it.
- Windows security (SmartScreen/antivirus) may show a warning for an unsigned executable from an unknown publisher. If that happens, choose the option to run anyway or consult your IT/teacher.

### How I built the executable (for maintainers)

I used PyInstaller to create a one-file executable. If you want to reproduce the build or create an updated EXE on Windows, run these commands from the project folder:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --onefile --name fuzzy_dynamic_pricing_system fuzzy_dynamic_pricing_system.py
```

Or run the included PowerShell helper:

```powershell
.\tools\build_exe.ps1
```

After a successful build, PyInstaller places the single executable in the `dist` folder; this cleanup step then moved the executable into the project root for easy access:

- `fuzzy_dynamic_pricing_system.exe` (project root)

If you are building on a different Windows machine, ensure the Python version and installed packages match what was used during packaging to avoid hidden import issues.

### Data files and samples

To keep the repository tidy, the full generated datasets have been archived and a small sample is provided:

- Full datasets (archived): `data/datasets_full.zip` — contains the original CSVs.
- Small samples (100 rows) for quick inspection:
  - `data/retail_dynamic_pricing_100000_sample_100.csv`
  - `data/fuzzy_pricing_results_100000_sample_100.csv`

If you need the full datasets unzipped, extract `data/datasets_full.zip`.

### Release ZIP

A release ZIP copy of the executable is available at `releases/fuzzy_dynamic_pricing_system.zip`. The single-file executable also remains in the project root for immediate use by your teacher.

---

## 7. Results and Interpretation

### What the output means
The results file gives recommended price changes per product, including:
- percentage adjustment
- final recommended price
- pricing decision category
- expected profit per unit

### How to interpret recommended adjustment
- Negative `price_change_pct`: discount suggested
- Near zero `price_change_pct`: keep base price
- Positive `price_change_pct`: price increase suggested

Decision labels summarize intensity:
- Large Discount, Small Discount, Keep Price, Small Increase, Large Increase

### How this helps retailers
This supports faster and more consistent pricing decisions by:
- reacting to uncertain market signals
- balancing demand and stock pressure
- preserving margin through minimum-price protection

---

## 8. Limitations

This implementation is a simulation/prototype.

Key limitations:
- data is synthetic, not real transaction history
- rules are predefined and not learned from outcomes
- external business constraints (promotions, legal limits, channel strategy) are not modeled

Real-world deployment would require:
- real sales and demand data
- real competitor and market data
- validated business rules and governance
- monitoring and periodic recalibration

---

## 9. Conclusion

This project shows how fuzzy logic can model uncertain retail pricing conditions and convert them into practical price recommendations.

By using fuzzy categories and rule-based reasoning, the system avoids rigid threshold behavior and produces more flexible decisions than fixed-rule pricing.

As a prototype, it is useful for learning and experimentation, and it provides a foundation that can be expanded with real-world data and operational business rules.
