import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# Data Load
# ==============================
df = pd.read_csv("stock_data.csv")

# Ensure Date column is datetime
df['Date'] = pd.to_datetime(df['Date'])

# ==============================
# Data Check
# ==============================
print(df.head())

# ==============================
# Moving Average (7-day)
# ==============================
df['MA7'] = df['Close'].rolling(window=7).mean()

# ==============================
# Plot Historical Price + Moving Average
# ==============================
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Close'], label='Close Price', marker='o')
plt.plot(df['Date'], df['MA7'], label='7-Day Moving Average', color='orange')
plt.xlabel("Date")
plt.ylabel("Price")
plt.title("Stock Price History & 7-Day Moving Average")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
