import pandas as pd

def csv_to_ply(csv_path, ply_path):
    """
    Converts a CSV file with x_coord, y_coord, z_coord columns to a PLY file (ASCII format).
    """
    df = pd.read_csv(csv_path)

    required_cols = {'x_coord', 'y_coord', 'z_coord'}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"CSV must have columns: {required_cols}")

    with open(ply_path, 'w') as f:
        f.write("ply\n")
        f.write("format ascii 1.0\n")
        f.write(f"element vertex {len(df)}\n")
        f.write("property float x\n")
        f.write("property float y\n")
        f.write("property float z\n")
        f.write("end_header\n")
        for _, row in df.iterrows():
            f.write(f"{row['x_coord']} {row['y_coord']} {row['z_coord']}\n")

    print(f"[✓] PLY file successfully written to: {ply_path}")

csv_to_ply(
    csv_path=r"Final Project\Result.csv",
    ply_path=r"Final Project\Final_ply.ply"
)