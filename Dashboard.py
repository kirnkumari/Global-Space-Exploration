import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import altair as alt

df = pd.read_csv("Global_Space_Exploration_Dataset.csv")

st.set_page_config(
    page_title="Global Space Exploration Dashboard",
    page_icon="🚀",
)
st.sidebar.title("🚀 GLOBAL SPACE")
page = st.sidebar.radio( "Select Page",
[ "📁 About Project", "🌏 Country Analysis", "📆 Year Analysis", "🚀 Mission Type Analysis", "💰 Budget Analysis", 
 "📈 Success Rate", "🛰 Technology Analysis", "📊 Dashboard Summary", "🌱 Environmental Impact" ]
)

if page == "📁 About Project":
    col1, col2, col3 = st.columns(3)
    with col1: 
        with st.container(border=True):
            st.metric("📄 Rows", df.shape[0])
    with col2:
        with st.container(border=True):
            st.metric("📑 Columns", df.shape[1])
    with col3:
        with st.container(border=True):
            st.metric("🌍 Countries", df["Country"].nunique())
        
    st.title("🚀 Global Space Exploration Data Analysis")
    st.header("""
    This Project Analyzes Global Space mission Data.
     To Analyze Global Space Data And Present Important Observation 
     Using Interactive visualization 
    
    # OBJECTIVES
    * 🎯 Analyzes Global Space Mission Data.
         Study Global Space Mission Details From Different Countries.
    * ✅ Analysis Mission Success.
         Compare Sucess Rates Of Different Mission Types.
    * 💰 Compare Mission Budgets.
        Analyze how much Countries Invest In Mission Space Mission.
    * 📆 Study Year Wise Trends.
         Observe / Analyze How Space Missions Have Change Over Time.
    * 📊 Data Visualization.
         Represent Data Using Graphs And Charts.
            
    # TOOLS USED 
    * 🐍 Python 
        It is main programming language which is used for the project.
    * 🐼 Pandas 
        It is mainly used for data cleaning, processing and Analysis.
    * 📊 Matplotlib
         It is used to create charts and graphs for visualization.
    * 📓 Jupyter Notebook
        It is used to write, run, and document python code.
    * 📁 Excel Data-Set
        It is a source of the space mission data.
    * 🌐 Streamlit
        Source of the space mission data dashboard to display the analysis result.           
    """)
    
elif page == "🌏 Country Analysis":
    st.title("🌏 Country Analysis")
    
    country = st.sidebar.selectbox(
        "Select Country",
        df["Country"].unique()
    )
    filtered_df = df[df["Country"] == country]
    st.dataframe(filtered_df)

    country_count = df["Country"].value_counts().reset_index()
    country_count.columns = ["Country", "Missions"]
    fig = px.bar(
    country_count,
    x="Country",
    y="Missions",
    color="Missions",
    title="Country-wise Space Missions",
    text="Missions",
    template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    country_count = df["Country"].value_counts().reset_index()
    country_count.columns = ["Country", "Missions"]

    fig = px.line(
        country_count,
        x="Country",
        y="Missions",
        markers=True,
        title="Country-wise Space Missions",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    country_count = df["Country"].value_counts().reset_index()
    country_count.columns = ["Country", "Missions"]
    fig = px.scatter(
        country_count,
        x="Country",
        y="Missions",
        color="Missions",
        size="Missions",
        title="Country-wise Space Missions",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    country_count = df["Country"].value_counts().reset_index()
    country_count.columns = ["Country", "Missions"]

    fig = px.treemap(
        country_count,
        path=["Country"],
        values="Missions",
        title="Country-wise Mission Share",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    country_count = df["Country"].value_counts().reset_index()
    country_count.columns = ["Country", "Missions"]

    fig = px.sunburst(
        country_count,
        path=["Country"],
        values="Missions",
        title="Country-wise Mission Share",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    country_count = df["Country"].value_counts().reset_index()
    country_count.columns = ["Country", "Missions"]

    fig = px.bar_polar(
        country_count,
        r="Missions",
        theta="Country",
        color="Missions",
        title="Country-wise Space Missions",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)
 

elif page == "📆 Year Analysis":
    st.title("📆 Year Analysis")

    Year = st.sidebar.selectbox(
        "Select Year",
        df["Year"].unique()
    )
    filtered_df = df[df["Year"] == Year]
    st.dataframe(filtered_df)

    year_count = df["Year"].value_counts().sort_index().reset_index()
    year_count.columns = ["Year", "Missions"]

    fig = px.line(
        year_count,
        x="Year",
        y="Missions",
        markers=True,
        title="Year-wise Mission Trend",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    year_count = df["Year"].value_counts().sort_index().reset_index()
    year_count.columns = ["Year", "Missions"]

    fig = px.bar(
        year_count,
        x="Year",
        y="Missions",
        color="Missions",
        text="Missions",
        title="🚀 Year-wise Space Missions",
        template="plotly_dark",
        color_continuous_scale="Blues"
    )

    fig.update_traces(
        textposition="outside",
        marker_line_color="white",
        marker_line_width=1
    )

    fig.update_layout(
        title_x=0.5,
        xaxis_title="Year",
        yaxis_title="Number of Missions",
        font=dict(size=15),
        height=550,
        xaxis=dict(tickmode="linear")
    )

    st.plotly_chart(fig, use_container_width=True)

elif page == "🚀 Mission Type Analysis":
    st.title("🚀 Mission Type")
    st.write("""Mission Type Analysis examines the different types of space missions
      in the dataset to understand their distribution, frequency, and performance.""")
    
    MissionType = st.sidebar.selectbox(
            "Select Mission Type",
            df["Mission Type"].unique()
        )
    filtered_df = df[df["Mission Type"] == MissionType]
    st.dataframe(filtered_df)

    # 1. Mission Type Distribution - Bar Chart
    mission_count = df["Mission Type"].value_counts().reset_index()
    mission_count.columns = ["Mission Type", "Count"]

    fig1 = px.bar(
        mission_count,
        x="Mission Type",
        y="Count",
        color="Mission Type",
        title="Mission Type Distribution",
        text="Count",
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True, key="mission_bar")


    # 2. Mission Type Percentage - Donut Chart
    fig2 = px.pie(
        mission_count,
        names="Mission Type",
        values="Count",
        hole=0.5,
        title="Percentage of Mission Types",
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True, key="mission_donut")


    # 3. Year-wise Mission Type - Stacked Bar Chart
    year_mission = df.groupby(
        ["Year", "Mission Type"]
    ).size().reset_index(name="Count")

    fig3 = px.bar(
        year_mission,
        x="Year",
        y="Count",
        color="Mission Type",
        title="Year-wise Mission Type Analysis",
        barmode="stack",
        template="plotly_dark"
    )
    st.plotly_chart(fig3, use_container_width=True, key="mission_year")


    # 4. Mission Type vs Budget
    mission_budget = df.groupby("Mission Type")[
        "Budget (in Billion $)"
    ].sum().reset_index()

    fig4 = px.bar(
        mission_budget,
        x="Mission Type",
        y="Budget (in Billion $)",
        color="Mission Type",
        title="Total Budget by Mission Type",
        template="plotly_dark"
    )
    st.plotly_chart(fig4, use_container_width=True, key="mission_budget")


    # 5. Mission Type vs Success Rate
    mission_success = df.groupby("Mission Type")[
        "Success Rate (%)"
    ].mean().reset_index()

    fig5 = px.bar(
        mission_success,
        x="Mission Type",
        y="Success Rate (%)",
        color="Mission Type",
        title="Average Success Rate by Mission Type",
        template="plotly_dark"
    )
    st.plotly_chart(fig5, use_container_width=True, key="mission_success")


    # 6. Mission Duration - Box Plot
    fig6 = px.box(
        df,
        x="Mission Type",
        y="Duration (in Days)",
        color="Mission Type",
        title="Mission Duration by Mission Type",
        template="plotly_dark"
    )
    st.plotly_chart(fig6, use_container_width=True, key="mission_duration")

elif page == "💰 Budget Analysis":
    st.title("💰 Budget Analysis")
    st.write("""Budget Analysis examines the amount of money spent on different 
    space missions and compares the budgets across countries and mission types
     to understand how financial resources are allocated in space exploration.""")
    
    # 1. Country-wise Total Budget - Bar Chart
    country_budget = df.groupby("Country")[
        "Budget (in Billion $)"
    ].sum().reset_index()

    fig1 = px.bar(
        country_budget,
        x="Country",
        y="Budget (in Billion $)",
        color="Country",
        title="Total Budget by Country",
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True, key="budget_country_bar")


    # 2. Budget Distribution - Pie Chart
    fig2 = px.pie(
        country_budget,
        names="Country",
        values="Budget (in Billion $)",
        title="Country-wise Budget Distribution",
        hole=0.4,
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True, key="budget_country_pie")


    # 3. Year-wise Budget - Line Chart
    year_budget = df.groupby("Year")[
        "Budget (in Billion $)"
    ].sum().reset_index().sort_values("Year")

    fig3 = px.line(
        year_budget,
        x="Year",
        y="Budget (in Billion $)",
        markers=True,
        title="Year-wise Budget Trend",
        template="plotly_dark"
    )
    st.plotly_chart(fig3, use_container_width=True, key="budget_year_line")


    # 4. Mission Type vs Budget - Bar Chart
    mission_budget = df.groupby("Mission Type")[
        "Budget (in Billion $)"
    ].sum().reset_index()

    fig4 = px.bar(
        mission_budget,
        x="Mission Type",
        y="Budget (in Billion $)",
        color="Mission Type",
        title="Budget by Mission Type",
        template="plotly_dark"
    )
    st.plotly_chart(fig4, use_container_width=True, key="budget_mission_bar")


    # 5. Budget Distribution - Histogram
    fig5 = px.histogram(
        df,
        x="Budget (in Billion $)",
        nbins=20,
        title="Distribution of Mission Budgets",
        template="plotly_dark"
    )
    st.plotly_chart(fig5, use_container_width=True, key="budget_histogram")


    # 6. Budget vs Success Rate - Scatter Plot
    fig6 = px.scatter(
        df,
        x="Budget (in Billion $)",
        y="Success Rate (%)",
        color="Mission Type",
        title="Budget vs Mission Success Rate",
        template="plotly_dark"
    )
    st.plotly_chart(fig6, use_container_width=True, key="budget_scatter")

elif page == ("📈 Success Rate"):
    st.title("📈 Success Rate")
    st.write("""
             Success Rate Analysis shows the percentage of successful 
             space missions over time or across different countries,
              helping evaluate mission performance and reliability.
             """)
   
    country_success = df.groupby("Country")["Success Rate (%)"].mean().reset_index()

    fig = px.bar(
    country_success,
    x="Country",
    y="Success Rate (%)",
    color="Success Rate (%)",
    text_auto=".1f",
    title="Average Success Rate by Country",
    template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    fig = px.scatter(
    df,
    x="Budget (in Billion $)",
    y="Success Rate (%)",
    color="Country",
    size="Success Rate (%)",
    title="Budget vs Success Rate",
    template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    country_success = df.groupby("Country")["Success Rate (%)"].mean().reset_index()

    fig = px.treemap(
        country_success,
        path=["Country"],
        values="Success Rate (%)",
        title="Average Success Rate by Country",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)
    
    country_success = df.groupby("Country")["Success Rate (%)"].mean().reset_index()

    fig = px.pie(
        country_success,
        names="Country",
        values="Success Rate (%)",
        title="Average Success Rate Share by Country",
        template="plotly_dark"
    )

    fig = px.histogram(
    df,
    x="Success Rate (%)",
    histnorm="probability density",
    nbins=20,
    color_discrete_sequence=["#00E5FF"],
    marginal="box",
    title="📈 Success Rate Distribution",
    template="plotly_dark"
    )

    fig.update_layout(title_x=0.5)

    st.plotly_chart(fig, use_container_width=True)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "⭐ Average Success Rate",
        f"{df['Success Rate (%)'].mean():.2f}%"
    )

    col2.metric(
        "🚀 Highest Success Rate",
        f"{df['Success Rate (%)'].max():.2f}%"
    )

    col3.metric(
        "📉 Lowest Success Rate",
        f"{df['Success Rate (%)'].min():.2f}%"
    )


elif page == ("🛰 Technology Analysis"):
    st.title("🛰 Technology Analysis")
    st.write("""Technology Analysis examines the different technologies used
      in space missions to understand which technologies are commonly used 
      and how they contribute to space exploration.""")
    
    # 1. Technology Usage Count
    technology_count = df["Technology Used"].value_counts().reset_index()
    technology_count.columns = ["Technology", "Count"]

    fig1 = px.bar(
        technology_count,
        x="Technology",
        y="Count",
        color="Technology",
        title="Technology Usage Distribution",
        text="Count",
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True, key="technology_bar")


    # 2. Technology Share Pie Chart
    fig2 = px.pie(
        technology_count,
        names="Technology",
        values="Count",
        title="Percentage of Technologies Used",
        hole=0.4,
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True, key="technology_pie")


    # 3. Technology vs Mission Type
    technology_mission = df.groupby(
        ["Technology Used", "Mission Type"]
    ).size().reset_index(name="Count")

    fig3 = px.bar(
        technology_mission,
        x="Technology Used",
        y="Count",
        color="Mission Type",
        barmode="group",
        title="Technology Used in Different Mission Types",
        template="plotly_dark"
    )
    st.plotly_chart(fig3, use_container_width=True, key="technology_mission")


    # 4. Technology vs Success Rate
    technology_success = df.groupby("Technology Used")[
        "Success Rate (%)"
    ].mean().reset_index()

    fig4 = px.bar(
        technology_success,
        x="Technology Used",
        y="Success Rate (%)",
        color="Technology Used",
        title="Average Success Rate by Technology",
        text_auto=".2f",
        template="plotly_dark"
    )
    st.plotly_chart(fig4, use_container_width=True, key="technology_success")


    # 5. Technology vs Budget
    technology_budget = df.groupby("Technology Used")[
        "Budget (in Billion $)"
    ].sum().reset_index()

    fig5 = px.bar(
        technology_budget,
        x="Technology Used",
        y="Budget (in Billion $)",
        color="Technology Used",
        title="Total Budget by Technology",
        text_auto=True,
        template="plotly_dark"
    )
    st.plotly_chart(fig5, use_container_width=True, key="technology_budget")


    # 6. Technology vs Mission Duration
    fig6 = px.box(
        df,
        x="Technology Used",
        y="Duration (in Days)",
        color="Technology Used",
        title="Mission Duration by Technology",
        template="plotly_dark"
    )
    st.plotly_chart(fig6, use_container_width=True, key="technology_duration")

elif page == "📊 Dashboard Summary":
    st.title("📊 Dashboard")
    col1,col2,col3=st.columns(3)
    col1.metric("Countries",12)
    col2.metric("Total Missions",3000)
    col3.metric("Mission Types",2)
    st.write("""The Dashboard Summary provides an overall view of the Global Space Exploration
        dataset through interactive charts and visualizations. It highlights important information 
        about space missions, countries, budgets, mission types, success rates, technologies,
          environmental impacts, and international collaborations.

Simple presentation line:

“This dashboard helps us understand global space exploration
 data through interactive charts. It allows us to compare different countries,
   analyze mission trends, and identify useful insights about space missions.”
Key Features
1. Country Analysis - Compares space missions across countries.
2. Budget Analysis - Shows the budget spent on space missions.
3. Year Analysis - Identifies yearly mission trends.
4. Mission Type Analysis - Compares different types of missions.
5. Success Rate Analysis - Examines mission success rates.
6. Technology Analysis - Shows technologies used in missions.
7. Environmental Impact - Analyzes the environmental impact of missions.
8. Collaboration Analysis - Examines collaborations between countries.""")

    # 1. Country-wise Missions
    country_count = df["Country"].value_counts().reset_index()
    country_count.columns = ["Country", "Missions"]

    fig1 = px.bar(
        country_count,
        x="Country",
        y="Missions",
        color="Country",
        title="Country-wise Space Missions",
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True, key="summary_country")


    # 2. Mission Type Distribution
    mission_count = df["Mission Type"].value_counts().reset_index()
    mission_count.columns = ["Mission Type", "Count"]

    fig2 = px.pie(
        mission_count,
        names="Mission Type",
        values="Count",
        title="Mission Type Distribution",
        hole=0.4,
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True, key="summary_mission")


    # 3. Year-wise Mission Trend
    year_count = df.groupby("Year").size().reset_index(name="Missions")
    year_count = year_count.sort_values("Year")

    fig3 = px.line(
        year_count,
        x="Year",
        y="Missions",
        markers=True,
        title="Year-wise Space Mission Trend",
        template="plotly_dark"
    )
    st.plotly_chart(fig3, use_container_width=True, key="summary_year")


    # 4. Budget by Country
    country_budget = df.groupby("Country")[
        "Budget (in Billion $)"
    ].sum().reset_index()

    fig4 = px.bar(
        country_budget,
        x="Country",
        y="Budget (in Billion $)",
        color="Budget (in Billion $)",
        title="Country-wise Total Mission Budget",
        template="plotly_dark"
    )
    st.plotly_chart(fig4, use_container_width=True, key="summary_budget")


    # 5. Success Rate by Mission Type
    mission_success = df.groupby("Mission Type")[
        "Success Rate (%)"
    ].mean().reset_index()

    fig5 = px.bar(
        mission_success,
        x="Mission Type",
        y="Success Rate (%)",
        color="Mission Type",
        title="Average Success Rate by Mission Type",
        template="plotly_dark"
    )
    st.plotly_chart(fig5, use_container_width=True, key="summary_success")


    # 6. Technology Usage
    technology_count = df["Technology Used"].value_counts().reset_index()
    technology_count.columns = ["Technology", "Count"]

    fig6 = px.bar(
        technology_count,
        x="Technology",
        y="Count",
        color="Technology",
        title="Technology Usage Distribution",
        template="plotly_dark"
    )
    st.plotly_chart(fig6, use_container_width=True, key="summary_technology")


    # 7. Environmental Impact
    impact_count = df["Environmental Impact"].value_counts().reset_index()
    impact_count.columns = ["Environmental Impact", "Count"]

    fig7 = px.pie(
        impact_count,
        names="Environmental Impact",
        values="Count",
        title="Environmental Impact Distribution",
        hole=0.4,
        template="plotly_dark"
    )
    st.plotly_chart(fig7, use_container_width=True, key="summary_impact")


    # 8. Collaboration Analysis
    collaboration_count = df["Collaborating Countries"].value_counts().head(10).reset_index()
    collaboration_count.columns = ["Collaborating Countries", "Count"]

    fig8 = px.bar(
        collaboration_count,
        x="Collaborating Countries",
        y="Count",
        title="Top 10 Collaborating Countries",
        color="Count",
        template="plotly_dark"
    )
    st.plotly_chart(fig8, use_container_width=True, key="summary_collaboration")

    
elif page == "🌱 Environmental Impact":
    st.title("🌱 Environmental Impact")
    
    st.write("""
    Environmental Impact shows the environmental effect of space 
    missions. This analysis compares missions based on their 
    impact level and helps identify more environmentally 
    friendly space activities. """)

    impact = df["Environmental Impact"].value_counts().reset_index()
    impact.columns = ["Impact", "Count"]

    fig = px.bar(
        impact,
        x="Impact",
        y="Count",
        color="Count",
        title="Environmental Impact",
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)

    impact = df["Environmental Impact"].value_counts().reset_index()
    impact.columns = ["Impact", "Count"]
    chart = alt.Chart(impact).mark_bar().encode(
        x=alt.X("Impact:N", title="Environmental Impact"),
        y=alt.Y("Count:Q", title="Count"),
        color="Impact:N",
        tooltip=["Impact", "Count"]
    ).properties(
        title="Environmental Impact"
    )
    st.altair_chart(chart, use_container_width=True)