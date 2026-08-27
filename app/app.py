import streamlit as st
import pandas as pd
import sys
from pathlib import Path


# ============================================================
# 1. PROJECT PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))


# ============================================================
# 2. IMPORT IDS PREDICTION ENGINE
# ============================================================

from utils.predict import predict_batch


# ============================================================
# 3. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Network Intrusion Detection System",
    page_icon="🛡️",
    layout="wide"
)


# ============================================================
# 4. TITLE
# ============================================================

st.title("🛡️ Network Intrusion Detection System")

st.write(
    "Upload a network-flow CSV file and the hierarchical "
    "IDS will classify each network flow."
)


# ============================================================
# 5. FILE UPLOAD
# ============================================================

uploaded_file = st.file_uploader(
    "Upload Network Flow CSV",
    type=["csv"]
)


# ============================================================
# 6. PROCESS FILE
# ============================================================

if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)

        st.success(
            f"File loaded successfully — {len(df):,} flows detected."
        )

        st.subheader("Dataset Preview")

        st.dataframe(
            df.head(10),
            use_container_width=True
        )

        # ----------------------------------------------------
        # Remove Label column if the uploaded dataset contains
        # the true label.
        # ----------------------------------------------------

        prediction_df = df.copy()

        label_columns = [
            col for col in prediction_df.columns
            if col.strip().lower() == "label"
        ]

        if label_columns:
            prediction_df = prediction_df.drop(
                columns=label_columns
            )

        # ----------------------------------------------------
        # Prediction button
        # ----------------------------------------------------

        if st.button(
            "🔍 Detect Intrusions",
            type="primary"
        ):

                # ----------------------------------------------------
                # Batch prediction
                # ----------------------------------------------------

            with st.spinner("🔍 Analyzing network traffic..."):

                predictions = predict_batch(prediction_df)

        
        # ----------------------------------------------------
        # Add predictions
        # ----------------------------------------------------

            results = df.copy()

            results["Prediction"] = predictions

            st.success("✅ Intrusion detection completed!")

            # ------------------------------------------------
            # Summary
            # ------------------------------------------------

            st.subheader("Detection Summary")

            total_flows = len(results)

            benign_count = (
                results["Prediction"] == "BENIGN"
            ).sum()

            attack_count = total_flows - benign_count

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Flows",
                f"{total_flows:,}"
            )

            col2.metric(
                "Benign",
                f"{benign_count:,}"
            )

            col3.metric(
                "Attacks",
                f"{attack_count:,}"
            )

            # ------------------------------------------------
            # Attack distribution
            # ------------------------------------------------

            st.subheader("Prediction Distribution")

            distribution = (
                results["Prediction"]
                .value_counts()
            )

            st.bar_chart(distribution)

            # ------------------------------------------------
            # Results
            # ------------------------------------------------

            st.subheader("Detection Results")

            st.dataframe(
                results,
                use_container_width=True
            )

            # ------------------------------------------------
            # Download results
            # ------------------------------------------------

            csv_data = results.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="⬇️ Download Results",
                data=csv_data,
                file_name="ids_predictions.csv",
                mime="text/csv"
            )

    except Exception as e:

        st.error(
            f"❌ Error processing file: {e}"
        )