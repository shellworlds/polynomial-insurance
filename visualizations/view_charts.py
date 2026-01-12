import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os
import sys

print("📊 INSURANCE POC VISUALIZATION SUMMARY")
print("="*60)

# Check if visualizations exist
vis_dir = 'visualizations'
if not os.path.exists(vis_dir):
    print("❌ Visualizations directory not found!")
    sys.exit(1)

# List all PNG files
png_files = [f for f in os.listdir(vis_dir) if f.endswith('.png')]
print(f"Found {len(png_files)} visualization files:")
for f in png_files:
    print(f"  • {f}")

if len(png_files) == 0:
    print("❌ No visualization files found!")
    sys.exit(1)

# Display each chart
fig, axes = plt.subplots(1, len(png_files), figsize=(16, 6) if len(png_files) > 1 else (8, 6))

if len(png_files) == 1:
    axes = [axes]

for idx, png_file in enumerate(png_files):
    img = mpimg.imread(os.path.join(vis_dir, png_file))
    axes[idx].imshow(img)
    axes[idx].set_title(png_file.replace('.png', '').replace('_', ' ').title())
    axes[idx].axis('off')

plt.tight_layout()
plt.show()

# Also show the broker presentation
if os.path.exists('broker_presentation.png'):
    print("\n📈 BROKER PRESENTATION CHART:")
    fig2 = plt.figure(figsize=(14, 10))
    img2 = mpimg.imread('broker_presentation.png')
    plt.imshow(img2)
    plt.axis('off')
    plt.title('Broker Presentation Summary', fontsize=16, pad=20)
    plt.show()
else:
    print("\n⚠️ broker_presentation.png not found")

print("\n📁 All visualizations are saved in: ~/insurance_poc/visualizations/")
print("   You can open them with any image viewer.")
