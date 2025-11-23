import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------- ADVANCED CSS ----------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

/* PAGE BACKGROUND */
.main {
    background: linear-gradient(135deg, #EAF6FF, #FFFFFF);
}

/* HEADER */
.header-title {
    text-align: center;
    font-size: 36px;
    font-weight: 700;
    color: #1A5276;
    padding: 20px;
    background: #ffffffd9;
    backdrop-filter: blur(12px);
    border-radius: 16px;
    margin-bottom: 25px;
    box-shadow: 0px 6px 18px rgba(0,0,0,0.08);
}

/* CARD / PANEL STYLE */
.card {
    background: rgba(255,255,255,0.8);
    padding: 20px;
    border-radius: 16px;
    border: 1px solid rgba(255,255,255,0.5);
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 20px rgba(0,0,0,0.05);
    margin-bottom: 25px;
    transition: 0.25s;
}

.card:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 22px rgba(0,0,0,0.12);
}

/* BUTTONS */
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #1B4F72, #2E86C1);
    color: white;
    border-radius: 12px;
    padding: 12px;
    border: none;
    font-weight: 600;
    cursor: pointer;
    transition: 0.25s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #154360, #1B4F72);
    transform: scale(1.03);
}

/* FILE UPLOAD AREA */
.css-1u2w18s {
    border-radius: 12px;
    border: 2px dashed #5DADE2;
}

/* DROPDOWNS AND INPUTS */
.stSelectbox, .stTextInput {
    background: white;
    border-radius: 12px;
    padding: 8px;
}

/* TABLE STYLE */
[data-testid="dataframe"] {
    border-radius: 10px;
    border: 2px solid #D6EAF8;
}

/* HIDE FOOTER */
footer {visibility: hidden;}
header {visibility: hidden;}

</style>
""", unsafe_allow_html=True)

# ---------------------- DASHBOARD CODE ----------------------

st.markdown('<div class="header-title">Hospital Patient Analytics Dashboard</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload Your CSV File:", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Add Stay Duration if dates exist
    if "Admission Date" in df.columns and "Discharge Date" in df.columns:
        df["Admission Date"] = pd.to_datetime(df["Admission Date"])
        df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])
        df["Stay Duration"] = (df["Discharge Date"] - df["Admission Date"]).dt.days

    # ---------- DATA PREVIEW ----------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Dataset Preview")
    st.dataframe(df)
    st.markdown('</div>', unsafe_allow_html=True)

    # ---------- FILTER PANEL ----------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Filter Data")

    filter_column = st.selectbox("Select column to filter:", ["None"] + df.columns.tolist())

    if filter_column != "None":
        options = df[filter_column].dropna().unique().tolist()
        selected_value = st.selectbox(f"Filter by value in {filter_column}:", options)
        df = df[df[filter_column] == selected_value]

    st.dataframe(df)
    st.markdown('</div>', unsafe_allow_html=True)

    # ---------- GRAPH PANEL ----------
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Visual Analytics")

    numeric_columns = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
    if "Stay Duration" in df.columns and "Stay Duration" not in numeric_columns:
        numeric_columns.append("Stay Duration")

    x_axis = st.selectbox("X-Axis:", df.columns.tolist() + (["Stay Duration"] if "Stay Duration" in df.columns else []))
    y_axis = st.selectbox("Y-Axis:", ["Count"] + numeric_columns)

    chart_type = st.selectbox("Graph Type:", ["Bar Chart", "Line Chart", "Pie Chart", "Histogram", "Box Plot"])

    if st.button("Generate Chart"):
        plt.figure(figsize=(9, 4))

        if y_axis == "Count":
            counts = df[x_axis].value_counts()

            if chart_type == "Bar Chart":
                sns.barplot(x=counts.index, y=counts.values, palette="Blues")
            elif chart_type == "Pie Chart":
                plt.pie(counts.values, labels=counts.index, autopct='%1.1f%%')
            elif chart_type == "Line Chart":
                plt.plot(counts.index, counts.values)
        else:
            if chart_type == "Bar Chart":
                sns.barplot(x=df[x_axis], y=df[y_axis], palette="coolwarm")
            elif chart_type == "Line Chart":
                plt.plot(df[x_axis], df[y_axis])
            elif chart_type == "Histogram":
                plt.hist(df[y_axis], bins=10, color="#2980B9")
            elif chart_type == "Box Plot":
                sns.boxplot(x=df[x_axis], y=df[y_axis])
            elif chart_type == "Pie Chart":
                st.warning("Pie chart works only with Count. Select Count as Y-axis.")
                st.stop()

        plt.xticks(rotation=30)
        st.pyplot(plt)

    st.markdown('</div>', unsafe_allow_html=True)
