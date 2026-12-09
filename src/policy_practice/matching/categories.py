"""Map Tracker Radar categories onto the purpose groups predicted by the purpose model
(see policy_practice.data.opp115.PURPOSE_GROUPS). Categories not listed are left out of verdicts."""

RADAR_TO_PURPOSE = {
    "Advertising": "advertising",
    "Ad Motivated Tracking": "advertising",
    "Analytics": "analytics",
    "Audience Measurement": "analytics",
}
