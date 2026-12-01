# Lab Proof: HomeGuard Security System Simulator

Observed output:
```text
==================================================
=== HomeGuard Security System ===
==================================================
Mode: AWAY


Time: 17:58:46
[READING] Living Room Motion: No activity
[READING] Kitchen Temperature: 86°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

Time: 17:58:46
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [17:58:46] Sending notification to homeowner...
[READING] Kitchen Temperature: 57°F (Abnormal)
[READING] Front Door: CLOSED
[READING] Bedroom Smoke: CLEAR

Time: 17:58:47
[READING] Living Room Motion: DETECTED
[ALERT!] 🚨 HIGH: SECURITY: Motion detected in Living Room while in AWAY mode!
[LOG] [17:58:47] Sending notification to homeowner...
[READING] Kitchen Temperature: 68°F (Normal)
[READING] Front Door: OPEN
[ALERT!] 🚨 HIGH: SECURITY: Front Door opened while in AWAY mode!
[LOG] [17:58:47] Sending notification to homeowner...
[READING] Bedroom Smoke: CLEAR
[ALERT!] 🔥 CRITICAL: SECURITY: Multiple sensors triggered simultaneously - possible break-in!
[LOG] [17:58:47] Sending emergency alert to homeowner and monitoring center...

==================================================
Simulation complete!
==================================================
```