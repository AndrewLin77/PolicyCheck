"""Map Tracker Radar categories onto the purpose groups predicted by the purpose model
(see PURPOSE_GROUPS in notebooks/01_data_prep.ipynb). Categories not listed are left out of verdicts.

Category counts in the US index (2026-12-07): CDN 4834, Analytics 943, Embedded Content 869,
Online Payment 574, Ad Motivated Tracking 458, Advertising 455, Third-Party Analytics Marketing 297,
Action Pixels 215, Session Replay 160, Audience Measurement 144, ... Infrastructure-like categories
(CDN, Embedded Content, Online Payment, Federated Login, ...) are deliberately not mapped to "service":
a policy that denies sharing "for advertising" says nothing about CDNs, so mapping them would invent
contradictions.
"""

RADAR_TO_PURPOSE = {
    "Advertising": "advertising",
    "Ad Motivated Tracking": "advertising",
    "Action Pixels": "advertising",                     # conversion pixels that report actions to ad platforms
    "Analytics": "analytics",
    "Audience Measurement": "analytics",
    "Third-Party Analytics Marketing": "analytics",     # analytics vendors whose data also feeds marketing
    "Session Replay": "analytics",                      # records what users do on the page
}
