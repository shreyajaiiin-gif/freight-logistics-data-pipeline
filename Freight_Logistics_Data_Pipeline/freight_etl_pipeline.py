import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "mysql+mysqlconnector://root:Classmate%40123@localhost/freight_analytics"
)

df = pd.read_sql("SELECT * FROM freight_cleaned;", engine)

print("Data extracted:", df.shape)

df['shipment_date'] = pd.to_datetime(df['shipment_date'])
df['month'] = df['shipment_date'].dt.to_period('M')

df['revenue_per_km'] = df['total_cost'] / df['distance_km']

carrier_performance = df.groupby('carrier_name').agg(
    total_revenue=('total_cost','sum'),
    avg_delay=('delayed_flag','mean')
).reset_index()

with pd.ExcelWriter("Freight_Report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Full_Data", index=False)
    carrier_performance.to_excel(writer, sheet_name="Carrier_Performance", index=False)

print("ETL completed and Excel report created.")

monthly_revenue = df.groupby('month').agg(
    total_revenue=('total_cost','sum'),
    shipments=('shipment_id','count')
).reset_index()

transport_performance = df.groupby('transport_mode').agg(
    total_revenue=('total_cost','sum'),
    avg_cost=('total_cost','mean')
).reset_index()

route_analysis = df.groupby(['origin_city','destination_city']).agg(
    shipments=('shipment_id','count'),
    revenue=('total_cost','sum')
).reset_index()

with pd.ExcelWriter("Freight_Report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Full_Data", index=False)
    carrier_performance.to_excel(writer, sheet_name="Carrier_Performance", index=False)
    monthly_revenue.to_excel(writer, sheet_name="Monthly_Revenue", index=False)
    transport_performance.to_excel(writer, sheet_name="Transport_Performance", index=False)
    route_analysis.to_excel(writer, sheet_name="Route_Analysis", index=False)