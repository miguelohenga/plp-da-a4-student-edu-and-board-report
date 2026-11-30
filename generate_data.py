import pandas as pd
import numpy as np

# --- Generator 1: Student Performance (Seed 55) ---
np.random.seed(55)
n_students = 1200

student_data = pd.DataFrame({
    'student_id': [f"STU-{i:04d}" for i in range(1, n_students + 1)],
    'gender': np.random.choice(['Male', 'Female'], n_students),
    'school_type': np.random.choice(['Public', 'Private'], n_students, p=[0.7, 0.3]),
    'county': np.random.choice(['Nairobi', 'Mombasa', 'Kisumu', 'Nakuru', 'Kiambu'], n_students),
    'attendance_rate': np.random.uniform(0.6, 1.0, n_students).round(2),
    'study_hours': np.random.normal(15, 5, n_students).round(1),
    'math_score': np.random.normal(65, 15, n_students).clip(0, 100).round(0),
    'english_score': np.random.normal(68, 12, n_students).clip(0, 100).round(0),
    'science_score': np.random.normal(62, 14, n_students).clip(0, 100).round(0)
})
student_data.to_csv("student_performance.csv", index=False)

# --- Generator 2: Duka Electronics (Seed 2026) ---
np.random.seed(2026)
n_orders = 1000
duka_data = pd.DataFrame({
    'order_id': [f"ORD-{i:04d}" for i in range(1, n_orders + 1)],
    'date': pd.date_range("2026-01-01", periods=n_orders, freq="6H").strftime("%Y-%m-%d"),
    'branch': np.random.choice(["Nairobi", "Mombasa", "Kisumu"], n_orders),
    'channel': np.random.choice(["Online", "In-Store"], n_orders),
    'product': np.random.choice(["Laptop", "Phone", "TV", "Headphones", "Charger"], n_orders),
    'units': np.random.randint(1, 5, n_orders),
    'price': np.random.randint(500, 30000, n_orders)
})
duka_data['revenue'] = duka_data['units'] * duka_data['price']
duka_data.to_csv("duka_sales.csv", index=False)
