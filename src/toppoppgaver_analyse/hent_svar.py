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
"""
TODO 

* app_ingress
* app_navn
* app_eier
* app_seksjon
"""
# %%
df["Created at"] = pd.to_datetime(df["Created at"], format="ISO8601")  # Transform dates
# %%
df["År"] = df["Created at"].dt.year
df["Måned"] = df["Created at"].dt.month
df["Dag"] = df["Created at"].dt.day
df["Dato"] = df["Created at"].dt.date
df["Ukedag"] = df["Created at"].dt.day_name()
df["Ukenummer"] = df["Created at"].dt.isocalendar().week
df["Time"] = df["Created at"].dt.hour
df["Minutt"] = df["Created at"].dt.minute
df["Sekund"] = df["Created at"].dt.second

# %%
df["FikkDuFilter"] = df["Fikk du gjort det du kom for?"]
# %%
df["KPI_Gjennomføring"] = df["FikkDuFilter"].astype("Int64")
df["KPI_Fremdrift"] = (
    df["Hjalp dette besøket deg videre?"].str.startswith("Ja", na=False).astype("Int64")
)
df["KPI_Handlingsklarhet"] = (
    df["Vet du hva du skal gjøre videre?"]
    .str.startswith("Ja", na=False)
    .astype("Int64")
)
df["KPI_fremdrift_ikke_relevant"] = (
    df["Hjalp dette besøket deg videre?"]
    .str.startswith("Ikke", na=False)
    .astype("Int64")
)
df["KPI_handlingsklarhet_ikke_relevant"] = (
    df["Vet du hva du skal gjøre videre?"]
    .str.startswith("Ikke", na=False)
    .astype("Int64")
)
df["KPI_Fremdrift_bin"] = df["Hjalp dette besøket deg videre?"].map(
    {"Ja, i stor grad": 1, "Ja, noe": 1, "Nei": 0}
)
df["KPI_Handlingsklarhet_bin"] = df["Vet du hva du skal gjøre videre?"].map(
    {"Ja, helt klart": 1, "Ja, delvis": 1, "Nei": 0}
)
df["Kontaktsenter_åpent"] = df["Time"].between(9, 15).astype(int)
# %%

# %%
df["Created at"] = df["Created at"].dt.tz_localize(None)
df.to_excel("../../data/2026Q4_total.xlsx", index=False)
