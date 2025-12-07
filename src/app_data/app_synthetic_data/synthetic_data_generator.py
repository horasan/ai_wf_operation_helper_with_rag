import pandas as pd
import random
from datetime import datetime, timedelta

batch_names = [
    "CUSTOMER_DAILY_UPDATE",
    "CUSTOMER_KYC_REFRESH",
    "ACCOUNTS_TD_INTEREST_ACCRUAL",
    "ACCOUNTS_DEBIT_SWEEP",
    "ACCOUNTS_NPA_CLASSIFICATION",
    "TREASURY_FX_REVALUATION",
    "TREASURY_MM_POSITION_UPDATE",
    "CREDIT_LOAN_DISBURSEMENT",
    "CREDIT_RISK_SCORING",
    "CREDIT_COLLECTIONS_UPDATE"
]

actions = [
    "restart_from_current_state",
    "restart_from_beginning",
    "finish_batch"
]

error_templates = [
    "Process halted due to missing field {} in table {}",
    "API timeout while fetching {} data from upstream service",
    "Database deadlock detected on table {} during {} operation",
    "Null values encountered in critical column {} for batch run",
    "Inconsistent data detected between {} and {} modules",
    "{} feed missing for processing date",
    "Record validation failed: {}",
    "Connection reset during write to {} repository"
]

fields = ["KYC_FLAG", "MTM_VALUE", "RATE_CODE", "ACCOUNT_STATUS", "CUSTOMER_SEGMENT"]
tables = ["CUSTOMER_MASTER", "ACCOUNT_BALANCE", "TD_RATE_MASTER", "LOAN_ACCOUNT", "TREASURY_POSITION"]
operations = ["update", "insert", "accrual", "revaluation", "synchronization"]
modules = ["Customer", "Accounts", "Treasury", "Credit"]

rows = []
start_time = datetime(2025, 2, 11, 0, 0, 0)
number_of_rows = 15
for i in range(number_of_rows):
    batch = random.choice(batch_names)
    ts = start_time + timedelta(minutes=i * random.randint(1, 5))
    action = random.choice(actions)

    template = random.choice(error_templates)
    error_msg = template.format(
        random.choice(fields),
        random.choice(tables)
    ) if "{}" in template else template

    if error_msg.count("{}") == 2:
        error_msg = template.format(
            random.choice(modules),
            random.choice(modules)
        )

    if "operation" in error_msg:
        error_msg = template.format(
            random.choice(tables),
            random.choice(operations)
        )

    rows.append([batch, ts.strftime("%Y-%m-%d %H:%M:%S"), error_msg, action])

df = pd.DataFrame(rows, columns=["batchName", "timestamp", "error_description", "nextaction"])

path = f"batch_status_{number_of_rows}.csv"

df.to_csv(path, index=False)
