import joblib
import pandas as pd
from pathlib import Path


# ============================================================
# 1. PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"


# ============================================================
# 2. LOAD MODELS
# ============================================================

main_model = joblib.load(
    MODEL_DIR / "main_balanced_xgb.pkl"
)

specialist_model = joblib.load(
    MODEL_DIR / "slow_attack_specialist.pkl"
)

label_encoder = joblib.load(
    MODEL_DIR / "label_encoder.pkl"
)

specialist_encoder = joblib.load(
    MODEL_DIR / "specialist_encoder.pkl"
)


# ============================================================
# 3. SPECIALIST FEATURES
# ============================================================

specialist_features = [
    "Avg Bwd Segment Size",
    "Bwd Packet Length Max",
    "Packet Length Variance",
    "Flow Packets/s",
    "Flow Bytes/s",
    "Total Fwd Packets",
    "Max Packet Length",
    "Packet Length Std",
    "Flow Duration"
]


# ============================================================
# 4. PREDICTION FUNCTION
# ============================================================

def predict_traffic(flow):

    # Make sure input is a DataFrame
    if not isinstance(flow, pd.DataFrame):
        flow = pd.DataFrame(flow)

    # Work on a copy
    flow = flow.copy()

    # ========================================================
    # 1. MAIN MODEL
    # ========================================================

    # IMPORTANT:
    # Do NOT strip column names here.
    # The main XGBoost was trained with the original
    # column names, including leading spaces.

    main_prediction_encoded = main_model.predict(flow)

    main_prediction = label_encoder.inverse_transform(
        main_prediction_encoded.astype(int)
    )[0]

    # ========================================================
    # 2. SLOW ATTACK SPECIALIST
    # ========================================================

    slow_attack_classes = [
        "DoS slowloris",
        "DoS Slowhttptest"
    ]

    if main_prediction in slow_attack_classes:

        # Make a separate copy for the specialist
        specialist_input = flow.copy()

        # Remove leading/trailing spaces ONLY for specialist
        specialist_input.columns = (
            specialist_input.columns.str.strip()
        )

        # Select the exact 9 specialist features
        specialist_input = specialist_input[
            specialist_features
        ]

        # Specialist prediction
        specialist_prediction_encoded = (
            specialist_model.predict(
                specialist_input
            )
        )

        specialist_prediction = (
            specialist_encoder.inverse_transform(
                specialist_prediction_encoded.astype(int)
            )[0]
        )

        return specialist_prediction

    # ========================================================
    # 3. OTHER CLASSES
    # ========================================================

    return main_prediction


def predict_batch(df):

    df = df.copy()

    # -----------------------------------------
    # Align input columns with training columns
    # -----------------------------------------

    expected_features = list(main_model.feature_names_in_)

    # Map stripped column names to actual input columns
    input_columns = {
        column.strip(): column
        for column in df.columns
    }

    missing_features = [
        feature
        for feature in expected_features
        if feature.strip() not in input_columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing features for main model: {missing_features}"
        )

    # Select columns in EXACT training order
    main_df = df[
        [input_columns[feature.strip()] for feature in expected_features]
    ].copy()

    # Give them EXACT names used during training
    main_df.columns = expected_features

    # -----------------------------------------
    # Main model prediction
    # -----------------------------------------

    main_encoded = main_model.predict(main_df)

    main_predictions = label_encoder.inverse_transform(
        main_encoded.astype(int)
    )

    final_predictions = main_predictions.copy()

    # Find rows predicted as slow attacks
    slow_classes = [
        "DoS slowloris",
        "DoS Slowhttptest"
    ]

    slow_mask = pd.Series(
        main_predictions
    ).isin(slow_classes).values

    if slow_mask.any():

        # Prepare specialist input
        specialist_df = df.loc[slow_mask].copy()

        specialist_df.columns = (
            specialist_df.columns.str.strip()
        )

        specialist_input = specialist_df[
            specialist_features
        ]

        specialist_encoded = specialist_model.predict(
            specialist_input
        )

        specialist_predictions = (
            specialist_encoder.inverse_transform(
                specialist_encoded.astype(int)
            )
        )

        final_predictions[slow_mask] = (
            specialist_predictions
        )

    return final_predictions


# ============================================================
# 5. BASIC TEST
# ============================================================

if __name__ == "__main__":

    print("✅ Main model loaded")
    print("✅ Specialist model loaded")
    print("✅ Main encoder loaded")
    print("✅ Specialist encoder loaded")

    print("\nMain classes:")
    print(label_encoder.classes_)

    print("\nSpecialist classes:")
    print(specialist_encoder.classes_)

    print("\nSpecialist features:")
    print(specialist_features)