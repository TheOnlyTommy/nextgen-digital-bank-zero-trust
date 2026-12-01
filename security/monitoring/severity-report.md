# NextGen Digital Bank Security Severity Report

## Purpose
Define demonstration alert severity classifications.

## Medium
Multiple failed authentication attempts within
the configured monitoring window.

## High
Repeated authentication failures or unauthorized
account access.

## Critical
Unauthorized simulated transfer attempts.

## Monitoring Window
10 minutes.

## Response Priorities

Medium:
Review authentication activity.

High:
Investigate the affected demonstration identity
and review related access events.

Critical:
Prioritize investigation of the simulated transfer
event and restrict affected demonstration access
where appropriate.

## Limitations
These classifications and thresholds are designed
for a local educational banking simulation.
They are not validated production security rules.
