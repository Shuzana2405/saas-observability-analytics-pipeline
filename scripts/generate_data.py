import os
import random
import uuid
from datetime import datetime, timedelta
import pandas as pd
from faker import Faker

fake = Faker()

# Configuration
NUM_ORGS = 15
NUM_USERS = 100
DAYS_OF_DATA = 30
TOTAL_EVENTS = 50000
START_DATE = datetime.now() - timedelta(days=DAYS_OF_DATA)

# 1. Generate Static Organizations and Users
org_ids = [str(uuid.uuid4())[:8] for _ in range(NUM_ORGS)]
org_tiers = {
    oid: random.choice(["Free", "Growth", "Enterprise"]) for oid in org_ids
}

user_pool = []
for _ in range(NUM_USERS):
    o_id = random.choice(org_ids)
    user_pool.append(
        {
            "user_id": str(uuid.uuid4())[:8],
            "org_id": o_id,
            "tier": org_tiers[o_id],
        }
    )

user_df = pd.DataFrame(user_pool)

# 2. Generate Activity and Performance Logs
features = ["Dashboard View", "Alert Trigger", "API Request", "Log Export", "Setting Update"]
endpoints = ["/api/v1/auth", "/api/v1/query", "/api/v1/metrics", "/api/v1/dashboards"]

activity_logs = []
performance_logs = []

for _ in range(TOTAL_EVENTS):
    user = random.choice(user_pool)
    # Distribute events over the 30-day window
    random_seconds = random.randint(0, DAYS_OF_DATA * 24 * 60 * 60)
    timestamp = START_DATE + timedelta(seconds=random_seconds)

    # Simulate technical errors (higher frequency for Free/Growth tiers to test business impact)
    status_code = random.choices(
        [200, 500],
        weights=[0.98, 0.02] if user["tier"] == "Enterprise" else [0.90, 0.10],
        k=1,
    )[0]

    # Activity Event
    activity_logs.append(
        {
            "timestamp": timestamp,
            "event_id": str(uuid.uuid4())[:8],
            "user_id": user["user_id"],
            "feature_clicked": random.choice(features),
            "status_code": status_code,
        }
    )

    # Performance Event (Simulate latency anomalies)
    # Enterprise users usually get faster routes, but let's spike latency randomly
    base_latency = random.randint(50, 250)
    if random.random() < 0.05:  # 5% chance of a major infrastructure spike
        base_latency += random.randint(1500, 3500)

    performance_logs.append(
        {
            "timestamp": timestamp,
            "user_id": user["user_id"],
            "endpoint": random.choice(endpoints),
            "response_time_ms": base_latency,
        }
    )

# Convert to DataFrames and sort chronologically
df_activity = pd.DataFrame(activity_logs).sort_values("timestamp")
df_performance = pd.DataFrame(performance_logs).sort_values("timestamp")

# Save to data directory
os.makedirs("data", exist_ok=True)
user_df.to_csv("data/users.csv", index=False)
df_activity.to_csv("data/user_activity_logs.csv", index=False)
df_performance.to_csv("data/performance_logs.csv", index=False)

print("Data successfully generated in the /data folder!")
