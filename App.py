import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px
import numpy as np
from streamlit_option_menu import option_menu

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Food Wastage Management System",
    page_icon="🍱",
    layout="wide"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.main{
    background:#f5f7fb;
}

/* Sidebar */

[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#0B6E4F,#128C7E);
}

/* Titles */

h1,h2,h3{
    color:#0B6E4F;
    font-weight:700;
}

/* Hero */
            
.hero{
    background:linear-gradient(135deg,#0B6E4F,#16A085,#1ABC9C);
    border-radius:24px;
    padding:32px 42px;
    color:white;
    box-shadow:0px 10px 25px rgba(0,0,0,0.20);

    display:flex;
    flex-direction:column;
    justify-content:space-evenly;
}

/* KPI */

.kpi-card{
    background:white;
    padding:20px;
    border-radius:20px;
    text-align:center;
    transition:0.4s;
    box-shadow:0px 5px 20px rgba(0,0,0,0.10);
}

.kpi-card:hover{

    transform:translateY(-8px);

    box-shadow:0px 15px 30px rgba(0,0,0,0.20);

}

/* Chart */

.chart-card{

    background:white;

    padding:18px;

    border-radius:20px;

    box-shadow:0px 5px 18px rgba(0,0,0,0.12);

}

/* Buttons */

.stButton>button{

    border-radius:10px;

    background:#0B6E4F;

    color:white;

    font-weight:bold;

}

</style>
""", unsafe_allow_html=True)

# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    providers = pd.read_csv("providers_data.csv")
    receivers = pd.read_csv("receivers_data.csv")
    food = pd.read_csv("food_listings_data.csv")
    claims = pd.read_csv("claims_data.csv")
    

    return providers, receivers, food, claims


providers, receivers, food, claims = load_data()
def get_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Yash1693051043",
        database="Food_Wastage_Management"
    )

    return connection

# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:
    
    st.markdown("""
    <style>

    .sidebar-logo{
        animation: bounce 2s infinite;
        display:block;
        margin:auto;
    }

    @keyframes bounce{

        0%{
            transform:translateY(0px);
        }

        50%{
            transform:translateY(-15px);
        }

        100%{
            transform:translateY(0px);
        }

    }

    </style>
    """, unsafe_allow_html=True)


    st.markdown("""
    <img 
    class="sidebar-logo"
    src="https://cdn-icons-png.flaticon.com/512/1046/1046784.png"
    width="100">
    """, unsafe_allow_html=True)


    st.markdown("## 🍱 Food Analytics")

    selected = option_menu(
        menu_title=None,
        options=[
            "Dashboard",
            "Analytics",
            "SQL Analysis",
            "CRUD Operations",
            "Food Search",
            "Providers",
            "Receivers",
            "Claims"
        ],
        icons=[
            "house",
            "bar-chart",
            "search",
            "building",
            "people",
            "clipboard-data"
        ],
        default_index=0
    )

# ==================================================
# HERO SECTION
# ==================================================

col1, col2 = st.columns([4.5,1], gap="small")

with col1:

  st.markdown("""
    <div class='hero'>

    <div style="
    font-size:36px;
    font-weight:800;
    line-height:1.15;
    margin:0;
    padding:0;
    color:white;
    ">
    🍱 Food Wastage Management System
    </div>

    <div style="
    font-size:24px;
    font-weight:700;
    line-height:1.25;
    margin-top:10px;
    margin-bottom:14px;
    color:white;
    ">
    Smart Food Redistribution & Analytics Dashboard
    </div>

    <div style="
    font-size:17px;
    font-weight:500;
    line-height:1.6;
    margin-bottom:20px;
    color:white;
    max-width:90%;
    ">
    Connect Providers, Receivers and Communities through data-driven food redistribution to reduce waste and maximize social impact.
    </div>

    <div style="
    display:inline-flex;
    align-items:center;
    padding:8px 18px;
    border-radius:30px;
    background:rgba(255,255,255,0.18);
    font-size:15px;
    font-weight:700;
    color:white;
    ">  
    🟢 Live Dashboard • Real-Time Analytics
    </div>

    </div>
    """, unsafe_allow_html=True)

with col2:

    st.image(
        "Food_wastage.png",
        width=230
    )
# ==================================================
# KPI SECTION
# ==================================================

total_food = len(food)
total_quantity = f"{int(food['Quantity'].sum()):,}"
total_providers = len(providers)
total_receivers = len(receivers)
total_claims = len(claims)
completed_claims = len(
    claims[claims["Status"]=="Completed"]
    )


st.markdown(
    "## 📊 Key Performance Indicators"
)
st.write("")

k1,k2,k3,k4,k5,k6 = st.columns(
    6,
    gap="small"
)



kpi_style = """
<div style="
background:{color};
height:150px;
border-radius:18px;
text-align:center;
color:white;
box-shadow:
0 0 10px rgba(255,255,255,0.8),
0 0 20px {color},
0 0 35px {color};
border:2px solid rgba(255,255,255,0.6);
display:flex;
flex-direction:column;
justify-content:center;
align-items:center;
">

<div style="
font-size:42px;
font-weight:800;
margin-bottom:12px;
">
{value}
</div>

<div style="
font-size:18px;
font-weight:700;
">
{title}
</div>

</div>
"""



with k1:

    st.markdown(
        kpi_style.format(
            color="#00C853",
            value=total_food,
            title="🍱 Food Listings"
        ),
        unsafe_allow_html=True
    )


with k2:

    st.markdown(
        kpi_style.format(
            color="#2196F3",
            value=total_quantity,
            title="📦 Total Quantity"
        ),
        unsafe_allow_html=True
    )


with k3:

    st.markdown(
        kpi_style.format(
            color="#FF9800",
            value=total_providers,
            title="🏢 Providers"
        ),
        unsafe_allow_html=True
    )


with k4:

    st.markdown(
        kpi_style.format(
            color="#9C27B0",
            value=total_receivers,
            title="🙋 Receivers"
        ),
        unsafe_allow_html=True
    )


with k5:

    st.markdown(
        kpi_style.format(
            color="#F44336",
            value=total_claims,
            title="📋 Claims"
        ),
        unsafe_allow_html=True
    )

with k6:

    st.markdown(
        kpi_style.format(
            color="#00897B",
            value=completed_claims,
            title="✅ Completed Claims"
        ),
        unsafe_allow_html=True
    )  

st.write("")
# ==================================================
# FILTERS
# ==================================================


with st.expander("🎛 Dashboard Filters", expanded=True):

    f1,f2,f3 = st.columns(3)

    with f1:

        city_filter = st.multiselect(
            "📍 Select City",
            food["Location"].unique(),
            default=food["Location"].unique()
        )

    with f2:

        food_filter = st.multiselect(
            "🍱 Select Food Type",
            food["Food_Type"].unique(),
            default=food["Food_Type"].unique()
        )

    with f3:

        meal_filter = st.multiselect(
            "🍽 Select Meal Type",
            food["Meal_Type"].unique(),
            default=food["Meal_Type"].unique()
        )

filtered_food = food[
    (food["Location"].isin(city_filter))
    &
    (food["Food_Type"].isin(food_filter))
    &
    (food["Meal_Type"].isin(meal_filter))
]
# ==================================================
# DASHBOARD PAGE START
# ==================================================

if selected == "Dashboard":

    st.header("📊 Dashboard Overview")

    col1, col2 = st.columns([2,2], gap="large")

    # Food Type Distribution
    with col1:

        food_type = (
            filtered_food["Food_Type"]
            .value_counts()
            .reset_index()
        )

        food_type.columns = [
            "Food Type",
            "Count"
        ]

        fig1 = px.bar(
            food_type,
            x="Food Type",
            y="Count",
            text="Count",
            color="Food Type",
            title="🍱 Food Type Distribution",
            color_discrete_sequence=[
            "#00C853",   # Green
            "#FF9800",   # Orange
            "#2196F3"    # Blue
            ]
        )

        fig1.update_layout(
            hovermode="x unified",
            height=420,
            title_x=0.5,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(size=16)
        )

        fig1.update_traces(
            textposition="inside"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )
        st.markdown("""
        <div style="
        background:#17324D;
        padding:18px;
        border-radius:12px;
        height:90px;
        display:flex;
        align-items:center;
        justify-content:center;
        text-align:center;
        color:#4EA5FF;
        font-size:18px;
        ">
        📌 Shows the distribution of Vegetarian, Vegan and Non-Vegetarian food listings.
        </div>
        """, unsafe_allow_html=True)

    # Meal Type Distribution
    with col2:

        meal = (
            filtered_food["Meal_Type"]
            .value_counts()
            .reset_index()
        )

        meal.columns = [
            "Meal Type",
            "Count"
        ]

        fig2 = px.pie(
            meal,
            names="Meal Type",
            values="Count",
            hole=0.45,
            title="🍽 Meal Type Distribution"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )
        st.markdown("""
        <div style="
        background:#17324D;
        padding:18px;
        border-radius:12px;
        height:90px;
        display:flex;
        align-items:center;
        justify-content:center;
        text-align:center;
        color:#4EA5FF;
        font-size:18px;
        ">
        📌 Displays the distribution of Breakfast, Lunch, Snacks and Dinner meals.
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # Second Row Charts
    row1, row2 = st.columns(2)

    with row1:

        city_qty = (
            filtered_food.groupby("Location")["Quantity"]
            .sum()
            .reset_index()
        )

        fig3 = px.bar(
            city_qty,
            x="Location",
            y="Quantity",
            color="Location",
            title="📍 City vs Quantity"
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )
        st.info(
    "📌 This chart compares food quantity across different cities. "
    "It helps identify locations with higher food availability for better redistribution planning."
)

    with row2:

        food_qty = (
            filtered_food.groupby("Food_Type")["Quantity"]
            .sum()
            .reset_index()
        )

        fig4 = px.bar(
            food_qty,
            x="Food_Type",
            y="Quantity",
            color="Food_Type",
            title="🍱 Food Type vs Quantity"
        )

        st.plotly_chart(
            fig4,
            use_container_width=True
        )
        st.info(
    "📌 This chart shows the total quantity available for each food type. "
    "It helps providers understand which food categories contribute the most."
)
           
        
        st.divider()
    st.subheader("🌳 Food Category Treemap")

    tree = px.treemap(
        filtered_food,
        path=["Food_Type", "Meal_Type"],
        values="Quantity",
        title="Food Hierarchy Analysis"
    )

    st.plotly_chart(
        tree,
        use_container_width=True
    )
    st.info(
    "📌 The treemap displays food hierarchy by Food Type and Meal Type. "
    "It helps analyze the contribution of each category in total quantity."
)

    st.divider()

    st.subheader("☀️ Food Category Sunburst")

    sun = px.sunburst(
        filtered_food,
        path=["Food_Type", "Meal_Type"],
        values="Quantity",
        title="Food Distribution Analysis"
    )

    st.plotly_chart(
        sun,
        use_container_width=True
    )
    st.info(
    "📌 The sunburst chart provides a detailed view of food distribution "
    "from Food Type to Meal Type based on quantity."
)
    
    st.divider()

    st.subheader("📌 Dashboard Insights & Objective")

    st.markdown("""
    ### 🎯 Main Objective

    The main objective of this Food Wastage Management Dashboard is to analyze
    food distribution patterns, reduce food wastage, and improve the connection
    between food providers and receivers.

    ### 📊 What We Get From This Dashboard

    - 🍱 Food Availability Analysis
    - 🏢 Provider Contribution Insights
    - 📍 Location-Based Food Distribution Analysis
    - 🙋 Receiver and Claim Analysis
    - 📈 Data-driven Decision Making

    ### 🌱 Overall Impact

    This dashboard helps organizations optimize food redistribution,
    reduce wastage, and support sustainable food management.
    """)

# ===== PART 2 YAHAN SE CONTINUE HOGA =====# ==================================================
# ANALYTICS PAGE
# ==================================================

elif selected == "Analytics":

    st.header("📈 Advanced Analytics")

    # ---------------- BIVARIATE ----------------

    col1,col2 = st.columns(2)

    with col1:

        qty_food = (
            filtered_food.groupby("Food_Type")
            ["Quantity"]
            .sum()
            .reset_index()
        )

        fig3 = px.bar(
            qty_food,
            x="Food_Type",
            y="Quantity",
            color="Food_Type",
            title="Food Type vs Quantity"
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    with col2:

        city_qty = (
            filtered_food.groupby("Location")
            ["Quantity"]
            .sum()
            .reset_index()
        )

        fig4 = px.bar(
            city_qty,
            x="Location",
            y="Quantity",
            color="Location",
            title="City vs Quantity"
        )

        st.plotly_chart(
            fig4,
            use_container_width=True
        )

    st.divider()

    # ---------------- HEATMAP ----------------

    st.subheader("🔥 Correlation Heatmap")

    numeric_data = filtered_food.select_dtypes(
        include=np.number
    )

    if len(numeric_data.columns) > 1:

        corr = numeric_data.corr()

        heatmap = px.imshow(
            corr,
            text_auto=True,
            aspect="auto",
            title="Correlation Matrix"
        )

        st.plotly_chart(
            heatmap,
            use_container_width=True
        )

    st.divider()

    # ---------------- TREEMAP ----------------

    st.subheader("🌳 Treemap Analysis")

    tree = px.treemap(
        filtered_food,
        path=[
            "Food_Type",
            "Meal_Type"
        ],
        values="Quantity",
        title="Food Hierarchy"
    )

    st.plotly_chart(
        tree,
        use_container_width=True
    )

    st.divider()

    # ---------------- SUNBURST ----------------

    st.subheader("☀️ Sunburst Analysis")

    sun = px.sunburst(
        filtered_food,
        path=[
            "Food_Type",
            "Meal_Type"
        ],
        values="Quantity",
        title="Food Category Breakdown"
    )

    st.plotly_chart(
        sun,
        use_container_width=True
    )

    st.divider()

    st.subheader("📥 Download Filtered Data")

    csv = filtered_food.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇ Download Food Listings CSV",
        data=csv,
        file_name="food_listings_report.csv",
        mime="text/csv"
    )

    # ---------------- PROVIDER PIE ----------------

    provider_chart = (
        providers["Type"]
        .value_counts()
        .reset_index()
    )

    provider_chart.columns = [
        "Provider Type",
        "Count"
    ]

    fig5 = px.pie(
        provider_chart,
        names="Provider Type",
        values="Count",
        hole=0.45,
        title="Provider Type Distribution"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )
# ==================================================
# SQL ANALYSIS 
# ==================================================

elif selected == "SQL Analysis":

    st.title("📊 SQL Query Insights")


    conn = get_connection()
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total SQL Queries",
            15
        )

    with col2:
        st.metric(
            "Total Food Listings",
            len(food)
        )

    with col3:
        st.metric(
            "Total Claims",
            len(claims)
        )

    query1 = """
    SELECT 
    City,
    COUNT(*) AS Total_Providers
    FROM providers
    GROUP BY City;
    """


    result = pd.read_sql(
        query1,
        conn
    )


    st.subheader(
        "Query 1: City Wise Providers"
    )


    st.dataframe(
        result,
        use_container_width=True
    )
    query2 = """
    SELECT 
    Food_Type,
    SUM(Quantity) AS Total_Quantity
    FROM food_listings
    GROUP BY Food_Type;

    """ 
    result2 = pd.read_sql(
    query2,
    conn
    )

    st.subheader(
    "Query 2: Food Type Wise Quantity"
    )

    st.dataframe(
    result2,
    use_container_width=True
    )
    
    query3 = """

    SELECT
    Location AS City,
    SUM(Quantity) AS Total_Food_Quantity
    FROM food_listings
    GROUP BY Location
    ORDER BY Total_Food_Quantity DESC;

    """

    result3 = pd.read_sql(
    query3,
    conn
    )

    st.subheader(
    "Query 3: City Wise Food Availability"
    )


    st.dataframe(
    result3,
    use_container_width=True
    )

    query4 = """

    SELECT
    p.Type AS Provider_Type,
    SUM(f.Quantity) AS Total_Quantity
    FROM providers p
    JOIN food_listings f
    ON p.Provider_ID = f.Provider_ID
    GROUP BY p.Type
    ORDER BY Total_Quantity DESC;

    """


    result4 = pd.read_sql(
    query4,
    conn
    )


    st.subheader(
    "Query 4: Provider Type Wise Food Contribution"
    )
    st.dataframe(
    result4,
    use_container_width=True
    )       
    query5 = """

    SELECT
    Status,
    COUNT(*) AS Total_Claims
    FROM claims
    GROUP BY Status
    ORDER BY Total_Claims DESC;

    """


    result5 = pd.read_sql(
    query5,
    conn
    )


    st.subheader(
    "Query 5: Claim Status Analysis"
    )

    st.dataframe(
    result5,
    use_container_width=True
    )
    query6 = """

    SELECT
    r.Name AS Receiver_Name,
    COUNT(c.Claim_ID) AS Total_Claims
    FROM receivers r
    JOIN claims c
    ON r.Receiver_ID = c.Receiver_ID
    GROUP BY r.Name
    ORDER BY Total_Claims DESC;

    """


    result6 = pd.read_sql(
    query6,
    conn
    )


    st.subheader(
    "Query 6: Receiver Wise Food Claims"
    )


    st.dataframe(
    result6,
    use_container_width=True
    )
    query7 = """

    SELECT
    p.Name AS Provider_Name,
    p.Type AS Provider_Type,
    f.Food_Name,
    f.Food_Type,
    f.Quantity,
    f.Location
    FROM providers p
    JOIN food_listings f
    ON p.Provider_ID = f.Provider_ID
    ORDER BY f.Quantity DESC;

    """


    result7 = pd.read_sql(
    query7,
    conn
    )


    st.subheader(
    "Query 7: Provider Wise Food Details"
    )


    st.dataframe(
    result7,
    use_container_width=True
    )
    query8 = """

    SELECT
    f.Food_Type,
    COUNT(c.Claim_ID) AS Total_Claims
    FROM food_listings f
    JOIN claims c
    ON f.Food_ID = c.Food_ID
    GROUP BY f.Food_Type
    ORDER BY Total_Claims DESC;

    """


    result8 = pd.read_sql(
    query8,
    conn
    )


    st.subheader(
    "Query 8: Food Type Wise Claims"
    )


    st.dataframe(
    result8,
    use_container_width=True
    )
    query9 = """

    SELECT
    p.City,
    COUNT(DISTINCT p.Provider_ID) AS Total_Providers,
    COUNT(DISTINCT r.Receiver_ID) AS Total_Receivers
    FROM providers p
    LEFT JOIN receivers r
    ON p.City = r.City
    GROUP BY p.City
    ORDER BY Total_Providers DESC;

    """


    result9 = pd.read_sql(
    query9,
    conn
    )


    st.subheader(
    "Query 9: City Wise Providers and Receivers"
    )


    st.dataframe(
    result9,
    use_container_width=True
    )
    query10 = """

    SELECT
    Food_Name,
    Food_Type,
    SUM(Quantity) AS Total_Quantity
    FROM food_listings
    GROUP BY 
    Food_Name,
    Food_Type
    ORDER BY Total_Quantity DESC
    LIMIT 10;

    """


    result10 = pd.read_sql(
    query10,
    conn
    )


    st.subheader(
    "Query 10: Top 10 Food Items by Quantity"
    )


    st.dataframe(
    result10,
    use_container_width=True
    )
    query11 = """

    SELECT
    Meal_Type,
    SUM(Quantity) AS Total_Quantity
    FROM food_listings
    GROUP BY Meal_Type
    ORDER BY Total_Quantity DESC;

    """


    result11 = pd.read_sql(
    query11,
    conn
    )


    st.subheader(
    "Query 11: Meal Type Wise Food Quantity"
    )


    st.dataframe(
    result11,
    use_container_width=True
    )
    query12 = """

    SELECT
    p.Name AS Provider_Name,
    p.Type AS Provider_Type,
    COUNT(f.Food_ID) AS Total_Listings
    FROM providers p
    JOIN food_listings f
    ON p.Provider_ID = f.Provider_ID
    GROUP BY 
    p.Name,
    p.Type
    ORDER BY Total_Listings DESC
    LIMIT 10;

    """


    result12 = pd.read_sql(
    query12,
    conn
    )


    st.subheader(
    "Query 12: Top Food Providers by Listings"
    )


    st.dataframe(
    result12,
    use_container_width=True
    )
    query13 = """

    SELECT
    r.Name AS Receiver_Name,
    SUM(f.Quantity) AS Total_Claimed_Quantity
    FROM receivers r
    JOIN claims c
    ON r.Receiver_ID = c.Receiver_ID
    JOIN food_listings f
    ON c.Food_ID = f.Food_ID
    GROUP BY r.Name
    ORDER BY Total_Claimed_Quantity DESC
    LIMIT 10;

    """


    result13 = pd.read_sql(
    query13,
    conn
    )


    st.subheader(
    "Query 13: Receiver Wise Claimed Food Quantity"
    )


    st.dataframe(
    result13,
    use_container_width=True
    )
    query14 = """

    SELECT
    p.Type AS Provider_Type,
    COUNT(f.Food_ID) AS Total_Food_Listings,
    SUM(f.Quantity) AS Total_Quantity
    FROM providers p
    JOIN food_listings f
    ON p.Provider_ID = f.Provider_ID
    GROUP BY p.Type
    ORDER BY Total_Quantity DESC;

    """


    result14 = pd.read_sql(
    query14,
    conn
    )


    st.subheader(
    "Query 14: Provider Type Wise Food Listings"
    )


    st.dataframe(
    result14,
    use_container_width=True
    )
    query15 = """

    SELECT
    f.Food_Name,
    f.Food_Type,
    c.Status,
    COUNT(c.Claim_ID) AS Total_Claims
    FROM food_listings f
    JOIN claims c
    ON f.Food_ID = c.Food_ID
    GROUP BY
    f.Food_Name,
    f.Food_Type,
    c.Status
    ORDER BY Total_Claims DESC;

    """


    result15 = pd.read_sql(
    query15,
    conn
    )


    st.subheader(
    "Query 15: Food Claim Status Analysis"
    )


    st.dataframe(
    result15,
    use_container_width=True
    )
    conn.close()

# ==================================================
# CRUD OPERATIONS
# ==================================================

elif selected == "CRUD Operations":

    st.title("📝 Food Listing Management")


    tab1, tab2, tab3 = st.tabs(
        [
            "➕ Add Food",
            "✏️ Update Food",
            "🗑️ Delete Food"
        ]
    )


    # ---------------- ADD FOOD ----------------

    with tab1:

        st.subheader("Add New Food Listing")


        food_id = st.number_input(
            "Food ID",
            min_value=1
        )


        provider_id = st.number_input(
            "Provider ID",
            min_value=1
        )


        food_name = st.text_input(
            "Food Name"
        )


        food_type = st.selectbox(
            "Food Type",
            [
                "Vegetarian",
                "Non-Vegetarian",
                "Vegan"
            ]
        )


        quantity = st.number_input(
            "Quantity",
            min_value=1
        )


        location = st.text_input(
            "Location"
        )


        meal_type = st.selectbox(
            "Meal Type",
            [
                "Breakfast",
                "Lunch",
                "Dinner",
                "Snacks"
            ]
        )


        if st.button("Add Food"):


            conn = get_connection()

            cursor = conn.cursor()


            query = """
            INSERT INTO food_listings
            (
            Food_ID,
            Provider_ID,
            Food_Name,
            Food_Type,
            Quantity,
            Location,
            Meal_Type
            )

            VALUES
            (%s,%s,%s,%s,%s,%s,%s)

            """


            values = (
                food_id,
                provider_id,
                food_name,
                food_type,
                quantity,
                location,
                meal_type
            )


            cursor.execute(
                query,
                values
            )


            conn.commit()


            st.success(
                "Food Added Successfully!"
            )


            conn.close()
    
    with tab2:

        st.subheader("Update Food Listing")


        food_id = st.number_input(
            "Enter Food ID to Update",
            min_value=1
            )


        new_quantity = st.number_input(
            "New Quantity",
            min_value=1
            )


        if st.button("Update Food"):

            conn = get_connection()

            cursor = conn.cursor()


            query = """
            UPDATE food_listings
            SET Quantity = %s
            WHERE Food_ID = %s
            """


            values = (
                new_quantity,
                food_id
            )


            cursor.execute(
                query,
                values
            )


            conn.commit()


            st.success(
                "Food Updated Successfully!"
            )


            conn.close()

    with tab3:

        st.subheader("Delete Food Listing")


        food_id = st.number_input(
           "Enter Food ID to Delete",
            min_value=1
        )


        if st.button("Delete Food"):

            conn = get_connection()

            cursor = conn.cursor()


            query = """
            DELETE FROM food_listings
            WHERE Food_ID = %s
            """


            cursor.execute(
                query,
                (food_id,)
            )


            conn.commit()


            st.success(
             "Food Deleted Successfully!"
            )


            conn.close()
# ==================================================
# FOOD SEARCH
# ==================================================

elif selected == "Food Search":

    st.header("🍱 Food Search")

    city = st.selectbox(
        "Select City",
        food["Location"].unique()
    )

    food_type = st.selectbox(
        "Select Food Type",
        food["Food_Type"].unique()
    )

    result = food[
        (food["Location"] == city)
        &
        (food["Food_Type"] == food_type)
    ]

    st.dataframe(
        result,
        use_container_width=True
    )

    st.download_button(
        "⬇ Download Result",
        result.to_csv(index=False),
        "food_result.csv",
        "text/csv"
    )

# ==================================================
# PROVIDERS
# ==================================================

elif selected == "Providers":

    st.title("🏢 Food Provider Search")

    st.write(
        "Search food providers and contact them directly"
    )


    col1, col2 = st.columns(2)


    with col1:

        city = st.selectbox(
            "Select City",
            ["All"] + sorted(
                providers["City"].unique()
            )
        )


    with col2:

        provider_type = st.selectbox(
            "Select Provider Type",
            ["All"] + sorted(
                providers["Type"].unique()
            )
        )


    filtered_providers = providers.copy()


    if city != "All":

        filtered_providers = filtered_providers[
            filtered_providers["City"] == city
        ]


    if provider_type != "All":

        filtered_providers = filtered_providers[
            filtered_providers["Type"] == provider_type
        ]


    st.subheader("📋 Available Providers")


    st.dataframe(
        filtered_providers[
            [
                "Name",
                "Type",
                "Address",
                "City",
                "Contact"
            ]
        ],
        use_container_width=True
    )

    provider_city = (
        providers["City"]
        .value_counts()
        .reset_index()
    )

    provider_city.columns = [
        "City",
        "Count"
    ]

    fig6 = px.bar(
        provider_city,
        x="City",
        y="Count",
        color="City",
        title="Providers by City"
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )

# ==================================================
# RECEIVERS
# ==================================================

elif selected == "Receivers":

    st.header("🙋 Receivers Information")

    # Filters
    col1, col2 = st.columns(2)

    with col1:
        selected_city = st.selectbox(
            "Select City",
            ["All"] + sorted(receivers["City"].unique())
        )

    with col2:
        selected_type = st.selectbox(
            "Select Receiver Type",
            ["All"] + sorted(receivers["Type"].unique())
        )

    # Filter Data
    filtered_receivers = receivers.copy()

    if selected_city != "All":
        filtered_receivers = filtered_receivers[
            filtered_receivers["City"] == selected_city
        ]

    if selected_type != "All":
        filtered_receivers = filtered_receivers[
            filtered_receivers["Type"] == selected_type
        ]

    # Table
    st.subheader("📋 Available Receivers")

    st.dataframe(
        filtered_receivers,
        use_container_width=True,
        hide_index=True
    )

    # Receiver Distribution Chart
    receiver_type = (
        filtered_receivers["Type"]
        .value_counts()
        .reset_index()
    )

    receiver_type.columns = [
        "Receiver Type",
        "Count"
    ]

    fig7 = px.pie(
        receiver_type,
        names="Receiver Type",
        values="Count",
        hole=0.45,
        title="Receiver Distribution"
    )

    fig7.update_layout(
        height=500
    )

    st.plotly_chart(
        fig7,
        use_container_width=True
    )

# ==================================================
# CLAIMS
# ==================================================

elif selected == "Claims":

    st.header("📦 Claims Dashboard")

    # Filters
    col1, col2 = st.columns(2)

    with col1:
        selected_status = st.selectbox(
            "Select Claim Status",
            ["All"] + sorted(claims["Status"].unique())
        )

    with col2:
        selected_receiver = st.selectbox(
            "Select Receiver ID",
            ["All"] + sorted(claims["Receiver_ID"].astype(str).unique())
        )

    # Filter Data
    filtered_claims = claims.copy()

    if selected_status != "All":
        filtered_claims = filtered_claims[
            filtered_claims["Status"] == selected_status
        ]

    if selected_receiver != "All":
        filtered_claims = filtered_claims[
            filtered_claims["Receiver_ID"].astype(str) == selected_receiver
        ]

    # Charts
    status = (
        filtered_claims["Status"]
        .value_counts()
        .reset_index()
    )

    status.columns = [
        "Status",
        "Count"
    ]

    col1, col2 = st.columns(2)

    with col1:

        fig8 = px.pie(
            status,
            names="Status",
            values="Count",
            hole=0.45,
            title="📊 Claim Status Distribution"
        )

        st.plotly_chart(
            fig8,
            use_container_width=True
        )

    with col2:

        fig9 = px.bar(
            status,
            x="Status",
            y="Count",
            color="Status",
            text="Count",
            title="📈 Claims Overview"
        )

        fig9.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            fig9,
            use_container_width=True
        )

    # Claims Table
    st.subheader("📋 Available Claims")

    st.dataframe(
        filtered_claims,
        use_container_width=True,
        hide_index=True
    )

    # Download Button
    st.download_button(
        "⬇ Download Claims Data",
        filtered_claims.to_csv(index=False),
        "claims.csv",
        "text/csv"
    )  # ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("""
<div style="
text-align:center;
padding:20px;
background:#0B6E4F;
color:white;
border-radius:15px;
margin-top:20px;
">

<h3>🍱 Food Wastage Management System</h3>

<p>
Developed using Python | SQL | Streamlit | Plotly
</p>

<p>
Food Redistribution & Analytics Dashboard
</p>

</div>
""", unsafe_allow_html=True)