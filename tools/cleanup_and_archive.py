import os
import shutil
import zipfile
import pandas as pd

root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
data_dir = os.path.join(root, 'data')
releases_dir = os.path.join(root, 'releases')

os.makedirs(releases_dir, exist_ok=True)

files = [
    'retail_dynamic_pricing_100000.csv',
    'fuzzy_pricing_results_100000.csv'
]

# Create a 100-row sample for each CSV
for f in files:
    src = os.path.join(data_dir, f)
    if os.path.exists(src):
        try:
            df = pd.read_csv(src, nrows=100)
            sample_path = os.path.join(data_dir, f.replace('.csv', '_sample_100.csv'))
            df.to_csv(sample_path, index=False)
            print('Created sample:', sample_path)
        except Exception as e:
            print('Failed to create sample for', src, e)
    else:
        print('File not found (skipping sample):', src)

# Zip the full CSVs into data/datasets_full.zip and remove originals
zip_path = os.path.join(data_dir, 'datasets_full.zip')
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in files:
        src = os.path.join(data_dir, f)
        if os.path.exists(src):
            z.write(src, arcname=f)
            print('Added to zip:', src)
            try:
                os.remove(src)
                print('Removed original:', src)
            except Exception as e:
                print('Failed to remove original:', src, e)
        else:
            print('Not found for zipping:', src)

# Create a releases ZIP with the exe (keep exe in root)
exe_name = 'fuzzy_dynamic_pricing_system.exe'
exe_path = os.path.join(root, exe_name)
release_zip = os.path.join(releases_dir, exe_name.replace('.exe', '.zip'))
if os.path.exists(exe_path):
    with zipfile.ZipFile(release_zip, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(exe_path, arcname=exe_name)
    print('Created release zip:', release_zip)
else:
    print('Exe not found at root:', exe_path)

# Remove build_artifacts and envs directories
for d in ['build_artifacts', 'envs']:
    path = os.path.join(root, d)
    if os.path.exists(path):
        try:
            shutil.rmtree(path)
            print('Removed directory:', path)
        except Exception as e:
            print('Failed to remove directory:', path, e)
    else:
        print('Directory not present (skipping):', path)

# Print final top-level listing
print('\nTop-level files and directories:')
for name in sorted(os.listdir(root)):
    print(name)
