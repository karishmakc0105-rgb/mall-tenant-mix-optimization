import pandas as pd
import numpy as np

np.random.seed(42)

zones_data = [
    ('Z01', 'Ground Floor', 'Central Atrium', 'Prime', 25000),
    ('Z02', 'Ground Floor', 'North Promenade', 'Prime', 20000),
    ('Z03', 'First Floor', 'Fashion Avenue', 'Standard', 30000),
    ('Z04', 'First Floor', 'East Wing', 'Standard', 22000),
    ('Z05', 'Second Floor', 'Tech & Lifestyle', 'Standard', 24000),
    ('Z06', 'Third Floor', 'Food Court & Multiplex', 'Destination', 28000),
]
zones_df = pd.DataFrame(zones_data, columns=['zone_id', 'floor_level', 'zone_name', 'zone_tier', 'total_area_sqft'])

brand_prefixes = {
    'Anchor': ['Lifestyle', 'Shoppers Stop', 'Marks & Spencer', 'Westside', 'Pantaloons', 'Max Mega', 'Reliance Trends', 'Central'],
    'Fashion': ['Zara', 'H&M', 'Uniqlo', 'FabIndia', 'Levis', 'Jack & Jones', 'Vero Moda', 'W Studio', 'Allen Solly', 'Van Heusen', 'Manyavar', 'Biba', 'Mango', 'Tommy Hilfiger', 'Calvin Klein', 'UCB', 'Pepe Jeans', 'AND', 'Global Desi', 'Louis Philippe', 'Peter England', 'Mufti', 'Rare Rabbit', 'Snitch', 'Skechers', 'Nike', 'Adidas', 'Puma', 'Bata Luxe', 'Aldo', 'Charles & Keith', 'Forest Essentials'],
    'F&B': ['Starbucks', 'Third Wave Coffee', 'Haldirams', 'Barbeque Nation', 'Chilis', 'Social Offline', 'Taco Bell', 'Burger King', 'KFC', 'Pizza Hut', 'Wow Momo', 'Baskin Robbins', 'Chaayos', 'Nandos', 'Punjab Grill', 'Pind Balluchi'],
    'Electronics': ['Croma', 'Reliance Digital', 'Apple Imagine', 'Samsung Plaza', 'Bose Audio', 'Sony Center', 'HP World', 'Dell Exclusive', 'Lenovo Store', 'Dyson Demo', 'Boat Flagship', 'OnePlus Experience'],
    'Services': ['Lenskart', 'Titan Eye+', 'Looks Salon', 'Geetanjali Salon', 'Kaya Skin Clinic', 'Bodycraft Spa', 'FixMyPhone', 'Forex Express', 'TravelDesk', 'Healthians Lab', 'DryClean Pro', 'GiftWrap Studio']
}

categories = ['Anchor', 'Fashion', 'F&B', 'Electronics', 'Services']
cat_counters = {c: 0 for c in categories}
tenants = []

for i in range(1, 81):
    z = zones_df.sample(1).iloc[0]
    cat = 'F&B' if z['zone_id'] == 'Z06' else np.random.choice(categories, p=[0.10, 0.40, 0.20, 0.15, 0.15])
    idx = cat_counters[cat]
    brand_list = brand_prefixes[cat]
    brand_name = f"{brand_list[idx % len(brand_list)]}" + (f" #{idx // len(brand_list) + 1}" if idx >= len(brand_list) else "")
    cat_counters[cat] += 1

    sqft = int(np.random.randint(4000, 9000)) if cat == 'Anchor' else int(np.random.randint(600, 2500))
    base_rent = float({'Prime': 280, 'Standard': 190, 'Destination': 220}[z['zone_tier']] + np.random.randint(-20, 30))
    rev_share = 0.08 if cat == 'F&B' else (0.04 if cat == 'Anchor' else 0.06)
    lease_end = pd.Timestamp('2026-12-16') + pd.to_timedelta(int(np.random.randint(25, 730)), unit='D')
    tenants.append([f'T{i:03d}', brand_name, cat, z['zone_id'], sqft, base_rent, rev_share, str(lease_end.date())])

tenants_df = pd.DataFrame(tenants, columns=[
    'tenant_id', 'tenant_name', 'category', 'zone_id', 'leased_sqft', 'base_rent_per_sqft', 'rev_share_pct', 'lease_end_date'
])

months = pd.date_range('2026-01-01', '2026-12-01', freq='MS')
perf_rows = []
for m in months:
    seasonality = 1.25 if m.month in [10, 11, 12] else (0.90 if m.month in [2, 6, 7] else 1.0)
    for _, t in tenants_df.iterrows():
        base_ff = {'Z01': 55000, 'Z02': 48000, 'Z03': 34000, 'Z04': 26000, 'Z05': 22000, 'Z06': 42000}[t['zone_id']]
        zone_ff = int(base_ff * seasonality * np.random.uniform(0.92, 1.08))
        conv_rate = np.random.uniform(0.032, 0.052) if (t['zone_id'] in ['Z01', 'Z02'] and t['category'] in ['Services', 'Electronics']) else np.random.uniform(0.08, 0.16)
        entries = int(zone_ff * conv_rate)
        dwell = round(float(np.random.uniform(18, 45) if t['category'] in ['F&B', 'Anchor'] else np.random.uniform(7, 20)), 1)
        avg_ticket = {'Anchor': 2200, 'Fashion': 3100, 'F&B': 650, 'Electronics': 8500, 'Services': 900}[t['category']]
        sales = round(float(entries * np.random.uniform(0.25, 0.45) * avg_ticket), 2)
        perf_rows.append([t['tenant_id'], str(m.date()), zone_ff, entries, dwell, sales])

perf_df = pd.DataFrame(perf_rows, columns=[
    'tenant_id', 'report_month', 'zone_footfall', 'store_entries', 'avg_dwell_mins', 'gross_sales_inr'
])

zones_df.to_csv('data/zones.csv', index=False)
tenants_df.to_csv('data/tenants.csv', index=False)
perf_df.to_csv('data/monthly_performance.csv', index=False)
