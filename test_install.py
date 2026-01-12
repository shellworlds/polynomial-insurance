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

# Test 3: Check if we can work with polynomial ideals
from sympy.polys.rings import ring
from sympy.polys.agca import ideal

R, (x1, x2) = ring('x1, x2', sp.ZZ)
I = ideal.ideal(R, [x1**2 + x2**2 - 1, x1*x2])
print(f"✓ Created polynomial ideal with {len(I.generators)} generators")

# Test 4: Generate synthetic insurance data
np.random.seed(42)
n_samples = 1000
data = pd.DataFrame({
    'age': np.random.normal(45, 15, n_samples).clip(18, 80),
    'annual_mileage': np.random.lognormal(9.5, 0.5, n_samples),
    'claims': np.random.poisson(0.1, n_samples),
    'premium': 500 + np.random.normal(0, 100, n_samples)
})
print(f"✓ Generated synthetic data: {len(data)} records")
print(f"  Columns: {list(data.columns)}")

print("\n✅ ALL TESTS PASSED! Ready for insurance POC development.")
