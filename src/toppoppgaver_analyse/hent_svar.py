# %%
import os

import pandas as pd
import skyra_data_wrapper.skyra_api as skyra

# %%

TOKEN = os.getenv("token", default="empty")
SURVEY_ID: str = ""
# %%
_ = skyra.find_surveys(token=TOKEN)
# %%
for i in _.json()["data"]["items"]:
    SURVEY_ID = i["id"]
# %%
skyra.download_survey(
    survey_id=SURVEY_ID,
    filename_path="../../data/2026Q4_total.csv",
    token=TOKEN,
    format="csv",
)
# %%
"""
Prep regneark
"""
df = pd.read_csv("../../data/2026Q4_total.csv")
# %%
# %%
df.to_excel("../../data/2026Q4_total.xlsx", index=False)
