# Lab Proof: HomeGuard Security System Simulator

Code: [`homeguard_system.py`](./homeguard_system.py)

Note: Each loop iteration simulates one minute using a short 0.5s delay (`delay=0.5`), so timestamps appear within a couple of seconds in the output. Because readings are randomized per iteration, rare multi-minute patterns (like a door open >5 minutes) do not always occur in a short 3-minute run.

Observed output (`AWAY` mode — security and safety alerts):
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY


Time: 19:15:26
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [19:15:26] Sending notification to homeowner...
[READING] Kitchen Temperature: 32°F (Abnormal)
[ALERT!] 🔥 CRITICAL: SAFETY: Kitchen temperature is 32°F (frozen pipe risk)!
[LOG] [19:15:26] Sending notification to homeowner...
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

Time: 19:15:26
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 46°F (Abnormal)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [19:15:26] Sending notification to homeowner...
[READING] Bedroom Smoke: CLEAR

Time: 19:15:27
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 62°F (Abnormal)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [19:15:27] Sending notification to homeowner...
[READING] Bedroom Smoke: CLEAR

==================================================
Simulation complete!
==================================================
```

Observed output (`HOME` mode — comfort notification without false security alerts):
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: HOME


Time: 19:15:27
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 49°F (Abnormal)
[ALERT!] ℹ️ LOW: COMFORT: Kitchen temperature is 49°F (outside 65-75°F comfort range).
[READING] Front Door: OPEN
[READING] Bedroom Smoke: CLEAR

Time: 19:15:27
[READING] Living Room Motion: DETECTED
[READING] Kitchen Temperature: 50°F (Abnormal)
[ALERT!] ℹ️ LOW: COMFORT: Kitchen temperature is 50°F (outside 65-75°F comfort range).
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

==================================================
Simulation complete!
==================================================
```
