import pandas as pd
from pathlib import Path


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = (
    BASE_DIR
    / "data"
    / "MachineLearningCSV"
    / "MachineLearningCVE"
)

OUTPUT_FILE = BASE_DIR / "data" / "ids_100_test.csv"


# ============================================================
# TARGET CLASSES
# ============================================================

target_counts = {
    "BENIGN": 18,
    "DoS GoldenEye": 18,
    "DoS Hulk": 18,
    "DoS Slowhttptest": 18,
    "DoS slowloris": 18,
    "Heartbleed": 10
}


collected = {
    label: []
    for label in target_counts
}


# ============================================================
# FIND CSV FILES
# ============================================================

csv_files = list(DATA_DIR.glob("*.csv"))

print("CSV files found:", len(csv_files))

if not csv_files:
    raise FileNotFoundError(
        f"No CSV files found in {DATA_DIR}"
    )


# ============================================================
# READ FILES IN SMALL CHUNKS
# ============================================================

for csv_file in csv_files:

    print("\nReading:", csv_file.name)

    for chunk in pd.read_csv(
        csv_file,
        chunksize=50000,
        low_memory=False
    ):

        # Find Label column safely
        label_column = None

        for column in chunk.columns:
            if column.strip().lower() == "label":
                label_column = column
                break

        if label_column is None:
            continue

        # Normalize label values
        labels = chunk[label_column].astype(str).str.strip()

        for target_label, required_count in target_counts.items():

            current_count = len(collected[target_label])

            if current_count >= required_count:
                continue

            matches = chunk[
                labels == target_label
            ]

            remaining = required_count - current_count

            if len(matches) > 0:

                matches = matches.head(remaining)

                collected[target_label].append(matches)

        # Stop if all classes are complete
        if all(
            len(pd.concat(collected[label]))
            >= target_counts[label]
            for label in target_counts
            if collected[label]
        ):
            pass


# ============================================================
# COMBINE RESULTS
# ============================================================

samples = []

for label, required_count in target_counts.items():

    if not collected[label]:

        print(
            f"⚠️ No samples found for: {label}"
        )

        continue

    class_df = pd.concat(
        collected[label],
        ignore_index=True
    ).head(required_count)

    print(
        f"{label}: {len(class_df)} samples"
    )

    samples.append(class_df)


# ============================================================
# CREATE FINAL DATASET
# ============================================================

if not samples:
    raise RuntimeError(
        "No matching samples were found."
    )


test_df = pd.concat(
    samples,
    ignore_index=True
)


# Shuffle rows
test_df = test_df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)


# Save
test_df.to_csv(
    OUTPUT_FILE,
    index=False
)


# ============================================================
# SUMMARY
# ============================================================

print("\n========================================")
print("✅ 100-ROW TEST DATASET CREATED")
print("========================================")

print("Shape:", test_df.shape)

print("\nClass distribution:")

print(
    test_df[
        [
            column
            for column in test_df.columns
            if column.strip().lower() == "label"
        ][0]
    ].value_counts()
)

print("\nSaved to:")
print(OUTPUT_FILE)