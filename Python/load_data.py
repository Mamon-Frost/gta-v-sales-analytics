import pandas as pd

pd.set_option('display.max_columns', None)   # show all columns
pd.set_option('display.width', None)         # don't wrap based on terminal width
pd.set_option('display.max_colwidth', None)  # don't truncate long text in cells

df = pd.read_csv("gta_v_worldwide_sales_player_analytics_2013_2026.csv")
print(df.columns.tolist())
print('='*50)
print(df.info())
print('='*50)
print(df.describe().T) # add T to not wrap up 
print('='*50)
print(df.shape) # columns, rows 
print('='*50)
print(df.isnull().sum()) # what column does have Null Values
print('='*50)
print(df.duplicated().sum()) # adds how many rows are duplicated
print('='*50)
print((df['digital_sales_percentage'] + df['physical_sales_percentage']).describe())
print((df['weekend_sales_percentage'] + df['weekday_sales_percentage']).describe())
print('='*50)
for col in ['country', 'platform', 'region', 'sales_channel', 'retailer', 'currency', 'season', 'release_phase', 'top_game_category', 'platform_generation']:
    print(col, df[col].unique(), '\n')
print('='*50) 
numeric_cols = df.select_dtypes(include='number').columns
print((df[numeric_cols] < 0).sum())
print('='*50)
bad_quarter = df[~(((df['month']-1)//3 + 1) == df['quarter'])]
print(len(bad_quarter))
print("="*50)
df['date'] = pd.to_datetime(df[['year','month']].assign(day=1))
print(df['date'].min(), df['date'].max())
print("="*50)
# Revenue by country
revenue_by_country = df.groupby('country')['gross_revenue_usd'].sum().sort_values(ascending=False)
print(revenue_by_country)
print("="*50)
## Revenue by platform
revenue_by_platform = df.groupby('platform')['gross_revenue_usd'].sum().sort_values(ascending=False)
print(revenue_by_platform)
print("="*50)
# Revenue By year
revenue_by_year = df.groupby('year')['gross_revenue_usd'].sum().sort_values(ascending=False)
print(revenue_by_year)
print("="*50)
# Revenue By year and month
revenue_by_month = df.groupby(['year', 'month'])['gross_revenue_usd'].sum().sort_values(ascending=False)
print(revenue_by_month)
# check for how many months are there in 2026 
print("="*50)
print(df[df['year'] == 2026]['month'].unique())
# check for active players by region
print("="*50)
players_by_region = df.groupby('region')['estimated_active_players'].sum().sort_values(ascending=False)
print(players_by_region)
# check for GTA Online vs Story mode players
print("="*50)
print(df[['gta_online_players','story_mode_players']].sum())
# Playtime distribution 
print("="*50)
print(df['average_playtime_hours'].describe())
# Discount vs revenue 
print("="*50)
print(df[['discount_percentage','gross_revenue_usd']].corr())
# Marketing campaign impact 
print("="*50)
print(df.groupby('marketing_campaign')['gross_revenue_usd'].mean())
# Refund rate vs sales 
print("="*50)
print(df[['refund_rate_percentage','units_sold']].corr())