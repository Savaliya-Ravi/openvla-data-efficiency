import os, random, shutil

data_path = "/home/ravi/projects/openvla_project/data/modified_libero_rlds/libero_10_no_noops/1.0.0"
out_path = "/home/ravi/projects/openvla_project/data/subsets"

os.makedirs(out_path, exist_ok=True)

files = os.listdir(data_path)
random.shuffle(files)

n = len(files)

for name, ratio in [("data_10", 0.1), ("data_50", 0.5)]:
    subset = files[:int(ratio*n)]
    folder = os.path.join(out_path, name)
    os.makedirs(folder, exist_ok=True)
    for f in subset:
        shutil.copy(os.path.join(data_path, f), folder)

print("done")