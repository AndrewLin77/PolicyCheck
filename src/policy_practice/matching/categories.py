"""Map Tracker Radar categories onto recipient classes predicted by the recipient model."""

RADAR_TO_RECIPIENT = {
    "Advertising": "advertisers",
    "Ad Motivated Tracking": "advertisers",
    "Analytics": "analytics",
    "Audience Measurement": "analytics",
    "Social - Share": "social_networks",
    "Social - Comment": "social_networks",
}
