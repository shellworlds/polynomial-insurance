print("Testing Insurance POC Dependencies...")
print("="*40)

# Test 1: Basic imports
import numpy as np
import pandas as pd
import sympy as sp
print("✓ Basic packages imported")

# Test 2: Create polynomial ring (core functionality)
x, y = sp.symbols('x y')
f = 3*x**2 + 2*x*y + y**2 - 5
print(f"✓ Created polynomial: {f}")
print(f"  Degree in x: {sp.degree(f, x)}")
print(f"  Degree in y: {sp.degree(f, y)}")

# Test 3: Check if we can work with polynomial ideals (new way)
from sympy import Poly
from sympy.polys.polytools import groebner

# Create polynomials
p1 = Poly(x**2 + y**2 - 1, x, y)
p2 = Poly(x*y, x, y)
print(f"✓ Created polynomials: {p1}, {p2}")

# Compute Gröbner basis (key for ideal operations)
G = groebner([p1, p2], x, y, order='lex')
print(f"✓ Computed Gröbner basis with {len(G)} polynomials")

# Test 4: Generate synthetic insurance data
np.random.seed(42)
n_samples = 1000
data = pd.DataFrame({
    'age': np.random.normal(45, 15, n_samples).clip(18, 80),
    'annual_mileage': np.random.lognormal(9.5, 0.5, n_samples),
    'claims': np.random.poisson(0.1, n_samples),
    'premium': 500 + np.random.normal(0, 100, n_samples)
})
print(f"\n✓ Generated synthetic insurance data:")
print(f"  Records: {len(data)}")
print(f"  Average age: {data['age'].mean():.1f}")
print(f"  Average premium: ${data['premium'].mean():.2f}")

print("\n✅ ALL TESTS PASSED! Ready for insurance POC development.")
