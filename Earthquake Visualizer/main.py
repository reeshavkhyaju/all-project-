import requests
from datetime import datetime, timedelta, timezone
import pandas as pd
import matplotlib.pyplot as plt

USGS_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

def fetch_earthquakes(start_date, end_date, min_mag=0.0):
   
    params = {
        "format": "geojson",
        "starttime": start_date,
        "endtime": end_date,
        "minmagnitude": min_mag,
        "limit": 20000,
        "orderby": "time-asc",
    }

    # Fetch data
    resp = requests.get(USGS_URL, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    features = data.get("features", [])

    if not features:
        return pd.DataFrame(columns=["time", "place", "mag", "depth_km", "lon", "lat", "date"])

    rows = []
    for f in features:
        props = f.get("properties", {})
        coords = f.get("geometry", {}).get("coordinates", [None, None, None])
        time_ms = props.get("time")
        time = datetime.fromtimestamp(time_ms / 1000.0, tz=timezone.utc).replace(tzinfo=None)

        rows.append({
            "time": time,
            "place": props.get("place"),
            "mag": props.get("mag"),
            "depth_km": coords[2],
            "lon": coords[0],
            "lat": coords[1],
        })

    df = pd.DataFrame(rows)
    df = df.dropna(subset=["time", "mag"])
    df["date"] = df["time"].dt.date

    return df.reset_index(drop=True)
def print_summary(df):
    total_quakes = len(df)
    print("Total earthquakes:", total_quakes)

    by_day = df.groupby("date").size()
    avg_per_day = by_day.mean()
    max_per_day = by_day.max()
    print("Avg per day:", f"{avg_per_day:.1f}", "| Max per day:", int(max_per_day))

    top = df.sort_values("mag", ascending=False).head(5).copy()
    top = top.rename(columns={"mag": "magnitude"})
    print("\nTop events by magnitude:")
    print(top[["time", "place", "magnitude"]].to_string(index=False))

def plot_daily_counts(df):
    counts = df.groupby("date").size().sort_index()
    plt.figure(figsize=(10, 4))
    plt.plot(counts.index, counts.values, marker="o")
    plt.title("Daily Earthquake Counts")
    plt.xlabel("Date")
    plt.ylabel("Number of Quakes")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_magnitude_hist(df):
    plt.figure(figsize=(8, 4))
    plt.hist(df["mag"], bins=20)
    plt.title("Magnitude Distribution")
    plt.xlabel("Magnitude")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

def plot_mag_vs_depth(df):
    sub = df.dropna(subset=["depth_km"])
    plt.figure(figsize=(8, 5))
    plt.scatter(sub["mag"], sub["depth_km"], alpha=0.6)
    plt.title("Magnitude vs Depth")
    plt.xlabel("Magnitude")
    plt.ylabel("Depth (km)")
    plt.tight_layout()
    plt.show()

def main():
    # Get today's date in UTC
    start_date = input("Start date [YYYY-MM-DD]: ").strip()
    end_date = input("End date [YYYY-MM-DD]: ").strip()
    min_mag = input("Minimum magnitude: ")

    today = datetime.now(timezone.utc).date()
    default_end = today
    default_start = today - timedelta(days=7)
    start_date = start_date or str(default_start)
    end_date = end_date or str(default_end)
    min_mag = float(min_mag) if min_mag else 2.5

    
   
    df = fetch_earthquakes(start_date, end_date, min_mag)

    if df.empty:
        print("No earthquakes found for the given filters.")
        return

    # Summarize the results
    print_summary(df)

    # Plot the data
    plot_daily_counts(df)
    plot_magnitude_hist(df)
    plot_mag_vs_depth(df)

main()




# start_date = input("Start date [YYYY-MM-DD]: ").strip()
# end_date = input("End date [YYYY-MM-DD]: ").strip()
# min_mag = input("Minimum magnitude: ")

# today = datetime.now(timezone.utc).date()
# default_end = today
# default_start = today - timedelta(days=7)
# start_date = start_date or str(default_start)
# end_date = end_date or str(default_end)
# min_mag = float(min_mag) if min_mag else 2.5

# df = fetch_earthquakes(start_date, end_date, min_mag=min_mag)





# df = fetch_earthquakes("2025-08-01", "2025-08-07", 2.5)
# total_quakes = len(df)
# print("Total earthquakes:", total_quakes)

# by_day = df.groupby("date").size()

# avg_per_day = by_day.mean()
# max_per_day = by_day.max()

    
# print("Avg per day:", f"{avg_per_day:.1f}", "| Max per day:", int(max_per_day))


# top = df.sort_values("mag", ascending=False).head(5)
# top = top.rename(columns={"mag": "magnitude"})




# params = {
#     "format": "geojson",
#     "starttime": "2025-08-01",
#     "endtime": "2025-08-07",
#     "minmagnitude": 2.5,
#     "limit": 20000,
#     "orderby": "time-asc",
# }

# resp = requests.get(USGS_URL, params=params)
# data = resp.json()

# print("Fetched", len(data.get("features", [])), "earthquakes.")
# print(data.keys())

# features = data["features"]
# rows = []

# for f in features:
#     props = f["properties"]
#     coords = f["geometry"]["coordinates"]
#     time_ms =  props["time"]
#     time = datetime.fromtimestamp(time_ms / 1000.0, tz=timezone.utc).replace(tzinfo=None)
#     rows.append({
#         "time": time,
#         "place": props["place"],
#         "mag": props["mag"],
#         "depth_km": coords[2],
#         "lon": coords[0],
#         "lat": coords[1],
#     })

# df = pd.DataFrame(rows)
# df = df.dropna(subset=["time", "mag"])
# df["date"] = df["time"].dt.date
# print(df.head(3))




# import requests
# from datetime import datetime, timezone
# import pandas as pd




# USGS_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# params = {
#     "format": "geojson",
#     "starttime": "2025-08-01",
#     "endtime": "2025-08-07",
#     "minmagnitude": 2.5,
#     "limit": 20000,
#     "orderby": "time-asc",
# }

# resp = requests.get(USGS_URL, params=params)
# data = resp.json()

# print("Fetched", len(data.get("features", [])), "earthquakes.")

# print(data.keys())


# features = data["features"]

# for f in features[:5]:
#     props = f["properties"]
#     coords = f["geometry"]["coordinates"]

#     # Print the place and magnitude
#     print(props["place"], props["mag"])

# for f in features[:5]:
#     props = f["properties"]
#     coords = f["geometry"]["coordinates"]
#     time_ms =  props["time"]
#     time = datetime.fromtimestamp(time_ms / 1000.0, tz=timezone.utc).replace(tzinfo=None)

#     # Print the place and magnitude
#     print(time, props["place"], props["mag"])



# rows = []

# for f in features:
#     props = f["properties"]
#     coords = f["geometry"]["coordinates"]
    
#     time_ms = props["time"]
#     time = datetime.fromtimestamp(time_ms / 1000.0, tz=timezone.utc).replace(tzinfo=None)
 
#     rows.append({
#         "time": time,
#         "place": props["place"],
#         "mag": props["mag"],
#         "depth_km": coords[2],
#         "lon": coords[0],
#         "lat": coords[1],
#     })

# for record in rows[:3]:
#     print(record)

# df = pd.DataFrame(rows)
# print(df.size)
# print(df.head())


# df = df.dropna(subset=["time", "mag"])


# df["date"] = df["time"].dt.date

# print(df.head(3))





