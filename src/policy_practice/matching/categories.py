"""Map Tracker Radar categories onto the purpose groups predicted by the purpose model
(see PURPOSE_GROUPS in notebooks/01_data_prep.ipynb). Categories not listed are left out of verdicts."""

RADAR_TO_PURPOSE = {
    "Advertising": "advertising",
    "Ad Motivated Tracking": "advertising",
    "Analytics": "analytics",
    "Audience Measurement": "analytics",
}
