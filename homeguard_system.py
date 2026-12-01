"""
HomeGuard Security System Simulator
Author: Sarthak Kanthaliya
Description: A smart home monitoring system that processes sensor readings
             and triggers alerts for security, safety, and comfort issues.
"""

import random
import time
from datetime import datetime

# =============================================================================
# Step 1: System Configuration & State
# =============================================================================
HOME_MODES = ["HOME", "AWAY", "SLEEP"]
ALERT_SEVERITIES = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

# Current system state
current_mode = "AWAY"


# =============================================================================
# Step 2: Data Structures (Dictionaries for Sensors and Alerts)
# =============================================================================
def create_sensor(sensor_id, location, sensor_type, threshold=None):
    """
    Creates a sensor data structure.

    Parameters:
    - sensor_id: Unique identifier for the sensor
    - location: Where the sensor is located (e.g., "Living Room")
    - sensor_type: Type of sensor ("motion", "temperature", "door", "smoke")
    - threshold: Optional threshold value for the sensor

    Returns:
    - A dictionary representing the sensor
    """
    sensor = {
        "id": sensor_id,
        "location": location,
        "type": sensor_type,
        "threshold": threshold,
        "current_value": None,
    }
    return sensor


def create_alert(severity, message, sensor_id, timestamp):
    """
    Creates an alert data structure.

    Parameters:
    - severity: Alert severity level (LOW, MEDIUM, HIGH, CRITICAL)
    - message: Description of the alert
    - sensor_id: ID of the sensor that triggered the alert
    - timestamp: When the alert was triggered

    Returns:
    - A dictionary representing the alert
    """
    alert = {
        "severity": severity,
        "message": message,
        "sensor_id": sensor_id,
        "timestamp": timestamp,
    }
    return alert


# Initialize sensors for the Peterson home (dictionary format)
sensors = [
    create_sensor("MOTION_001", "Living Room", "motion"),
    create_sensor("TEMP_001", "Kitchen", "temperature", threshold=35),
    create_sensor("DOOR_001", "Front Door", "door"),
    create_sensor("SMOKE_001", "Bedroom", "smoke"),
]


# =============================================================================
# Step 3: Conditional Logic (Abnormal Readings & Security Rules)
# =============================================================================
def is_abnormal_reading(sensor, reading_value):
    """
    Checks if a sensor reading is abnormal based on sensor type and thresholds.

    Parameters:
    - sensor: Sensor dictionary
    - reading_value: The current reading from the sensor

    Returns:
    - True if the reading is abnormal, False otherwise
    """
    if reading_value is None:
        return False

    sensor_type = sensor["type"]

    if sensor_type == "temperature":
        low_threshold = sensor["threshold"] if sensor.get("threshold") is not None else 35
        return reading_value < low_threshold or reading_value > 95
    elif sensor_type == "motion":
        return bool(reading_value)
    elif sensor_type == "door":
        return reading_value == "OPEN"
    elif sensor_type == "smoke":
        return reading_value == "DETECTED"
    else:
        return False


def should_trigger_security_alert(sensor, reading_value, system_mode):
    """
    Determines if a security alert should be triggered.

    Parameters:
    - sensor: Sensor dictionary
    - reading_value: The current reading from the sensor
    - system_mode: Current system mode (HOME, AWAY, SLEEP)

    Returns:
    - True if a security alert should be triggered, False otherwise
    """
    if system_mode not in HOME_MODES:
        return False

    sensor_type = sensor["type"]

    if system_mode == "AWAY":
        if sensor_type == "motion" and reading_value:
            return True
        if sensor_type == "door" and reading_value == "OPEN":
            return True
    elif system_mode == "SLEEP":
        # Exterior doors trigger alerts while sleeping; interior motion does not
        if sensor_type == "door" and reading_value == "OPEN":
            return True

    return False


# =============================================================================
# Step 4: Core Processing, Alerting, and Logging Functions
# =============================================================================
def generate_reading(sensor):
    """
    Generates a realistic reading for a sensor.

    Parameters:
    - sensor: Sensor dictionary

    Returns:
    - A realistic reading value based on sensor type
    """
    sensor_type = sensor["type"]

    if sensor_type == "temperature":
        return random.randint(30, 100)
    elif sensor_type == "motion":
        return random.choice([True, False])
    elif sensor_type == "door":
        return random.choice(["OPEN", "CLOSED"])
    elif sensor_type == "smoke":
        # Smoke events are rare in normal operation
        return random.choices(["CLEAR", "DETECTED"], weights=[0.85, 0.15])[0]
    return None


def check_security_alerts(sensor, reading_value, system_mode, timestamp):
    """Checks for security alerts based on sensor reading and system mode."""
    if not should_trigger_security_alert(sensor, reading_value, system_mode):
        return []

    location = sensor["location"]
    if sensor["type"] == "motion":
        msg = f"SECURITY: Motion detected in {location} while in {system_mode} mode!"
    else:
        msg = f"SECURITY: {location} opened while in {system_mode} mode!"
    return [create_alert("HIGH", msg, sensor["id"], timestamp)]


def check_safety_alerts(sensor, reading_value, timestamp):
    """Checks for safety hazards such as extreme temperatures or smoke."""
    sensor_type = sensor["type"]
    location = sensor["location"]
    sensor_id = sensor["id"]

    if sensor_type == "temperature":
        low_threshold = sensor["threshold"] if sensor.get("threshold") is not None else 35
        if reading_value < low_threshold:
            msg = f"SAFETY: {location} temperature is {reading_value}°F (frozen pipe risk)!"
            return [create_alert("CRITICAL", msg, sensor_id, timestamp)]
        if reading_value > 95:
            msg = f"SAFETY: {location} temperature is {reading_value}°F (equipment failure risk)!"
            return [create_alert("CRITICAL", msg, sensor_id, timestamp)]
    elif sensor_type == "smoke" and reading_value == "DETECTED":
        msg = f"SAFETY: Smoke detected in {location} (fire risk)!"
        return [create_alert("CRITICAL", msg, sensor_id, timestamp)]

    return []


def check_comfort_alerts(sensor, reading_value, system_mode, timestamp):
    """Checks for comfort temperature notifications when in HOME mode."""
    if system_mode != "HOME" or sensor["type"] != "temperature":
        return []

    low_threshold = sensor["threshold"] if sensor.get("threshold") is not None else 35
    if low_threshold <= reading_value <= 95 and (reading_value < 65 or reading_value > 75):
        msg = f"COMFORT: {sensor['location']} temperature is {reading_value}°F (outside 65-75°F comfort range)."
        return [create_alert("LOW", msg, sensor["id"], timestamp)]

    return []


def process_reading(sensor, reading_value, system_mode):
    """
    Processes a sensor reading and determines if alerts are needed.

    Parameters:
    - sensor: Sensor dictionary
    - reading_value: The reading from the sensor
    - system_mode: Current system mode

    Returns:
    - A list of alerts (empty if no alerts needed)
    """
    timestamp = datetime.now().strftime("%H:%M:%S")
    alerts = []
    alerts.extend(check_security_alerts(sensor, reading_value, system_mode, timestamp))
    alerts.extend(check_safety_alerts(sensor, reading_value, timestamp))
    alerts.extend(check_comfort_alerts(sensor, reading_value, system_mode, timestamp))
    return alerts


def trigger_alert(alert):
    """
    Displays an alert to the user.

    Parameters:
    - alert: Alert dictionary
    """
    severity_symbol = {
        "LOW": "ℹ️",
        "MEDIUM": "⚠️",
        "HIGH": "🚨",
        "CRITICAL": "🔥",
    }

    symbol = severity_symbol.get(alert["severity"], "⚠️")
    print(f"[ALERT!] {symbol} {alert['severity']}: {alert['message']}")


def log_event(message, timestamp=None):
    """
    Logs an event to the console.

    Parameters:
    - message: The message to log
    - timestamp: Optional timestamp (uses current time if not provided)
    """
    if timestamp is None:
        timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[LOG] [{timestamp}] {message}")


# =============================================================================
# Step 5: Sensor Class (Object-Oriented Representation)
# =============================================================================
class Sensor:
    """
    Represents a sensor in the HomeGuard system.
    """

    def __init__(self, sensor_id, location, sensor_type, threshold=None):
        """
        Initializes a new sensor.

        Parameters:
        - sensor_id: Unique identifier for the sensor
        - location: Where the sensor is located
        - sensor_type: Type of sensor ("motion", "temperature", "door", "smoke")
        - threshold: Optional threshold value for the sensor
        """
        self.id = sensor_id
        self.location = location
        self.type = sensor_type
        self.threshold = threshold
        self.current_value = None

    def to_dict(self):
        """Returns a dictionary view of the sensor metadata."""
        return {
            "id": self.id,
            "location": self.location,
            "type": self.type,
            "threshold": self.threshold,
            "current_value": self.current_value,
        }

    def read(self):
        """
        Generates and stores a new reading for this sensor.

        Returns:
        - The reading value
        """
        self.current_value = generate_reading({"type": self.type})
        return self.current_value

    def isAbnormal(self):
        """
        Checks if the current reading is abnormal.

        Returns:
        - True if the reading is abnormal, False otherwise
        """
        return is_abnormal_reading(self.to_dict(), self.current_value)

    def format_reading(self):
        """Returns a formatted display line for the current sensor reading."""
        if self.type == "temperature":
            status = "Normal" if 65 <= self.current_value <= 75 else "Abnormal"
            return f"[READING] {self.location} Temperature: {self.current_value}°F ({status})"
        if self.type == "motion":
            status = "DETECTED" if self.current_value else "No activity"
            return f"[READING] {self.location} Motion: {status}"
        if self.type == "door":
            return f"[READING] {self.location}: {self.current_value}"
        if self.type == "smoke":
            return f"[READING] {self.location} Smoke: {self.current_value}"
        return f"[READING] {self.location}: {self.current_value}"

    def reset(self):
        """
        Resets the sensor's current reading to None.
        """
        self.current_value = None

    def __str__(self):
        """
        Returns a string representation of the sensor.
        """
        status = "No reading" if self.current_value is None else str(self.current_value)
        return f"{self.id} ({self.location}): {status}"


# =============================================================================
# Step 6: Main Simulation Loop
# =============================================================================
def check_combined_alerts(triggered_security_ids, smoke_detected, high_temp_detected, current_time):
    """Checks for multi-sensor patterns like break-ins or combined fire hazards."""
    combined_alerts = []

    # Multiple distinct security sensors triggered in the same minute
    if len(triggered_security_ids) >= 2:
        sensors_list = ", ".join(sorted(triggered_security_ids))
        combined_alerts.append(
            create_alert(
                "CRITICAL",
                f"SECURITY: Multiple sensors triggered simultaneously ({sensors_list}) - possible break-in!",
                "SYSTEM",
                current_time,
            )
        )

    # Smoke combined with high temperature indicates an active fire hazard
    if smoke_detected and high_temp_detected:
        combined_alerts.append(
            create_alert(
                "CRITICAL",
                "EMERGENCY: Smoke detected alongside high temperature (>95°F) - active fire hazard!",
                "SYSTEM",
                current_time,
            )
        )

    return combined_alerts


def run_simulation(duration_minutes=5, system_mode=None, delay=0.5):
    """
    Runs the HomeGuard security system simulation.

    Parameters:
    - duration_minutes: How long to run the simulation (default: 5 minutes)
    - system_mode: System mode (HOME, AWAY, SLEEP); defaults to current_mode
    - delay: Seconds to pause between simulated minutes (default: 0.5)
    """
    if system_mode is None:
        system_mode = current_mode
    if system_mode not in HOME_MODES:
        raise ValueError(f"Invalid system mode: {system_mode}. Must be one of {HOME_MODES}")

    print("=" * 50)
    print("=== HomeGuard Security System ===")
    print("=" * 50)
    print(f"Mode: {system_mode}\n")

    # Use sensor objects instead of dictionaries
    sim_sensors = [
        Sensor("MOTION_001", "Living Room", "motion"),
        Sensor("TEMP_001", "Kitchen", "temperature", threshold=35),
        Sensor("DOOR_001", "Front Door", "door"),
        Sensor("SMOKE_001", "Bedroom", "smoke"),
    ]

    # Track consecutive minutes each door stays open
    door_open_minutes = {}

    # Simulate time passing (each iteration = 1 minute)
    for minute in range(duration_minutes):
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"\nTime: {current_time}")

        triggered_security_ids = set()
        smoke_detected = False
        high_temp_detected = False

        # Read all sensors
        for sensor in sim_sensors:
            reading = sensor.read()
            print(sensor.format_reading())

            if sensor.type == "door":
                if reading == "OPEN":
                    door_open_minutes[sensor.id] = door_open_minutes.get(sensor.id, 0) + 1
                else:
                    door_open_minutes[sensor.id] = 0
            elif sensor.type == "smoke" and reading == "DETECTED":
                smoke_detected = True
            elif sensor.type == "temperature" and reading > 95:
                high_temp_detected = True

            # Process the reading and trigger alerts if needed
            sensor_dict = sensor.to_dict()
            alerts = process_reading(sensor_dict, reading, system_mode)

            if should_trigger_security_alert(sensor_dict, reading, system_mode):
                triggered_security_ids.add(sensor.id)

            # Trigger all alerts
            for alert in alerts:
                trigger_alert(alert)
                if alert["severity"] in ["HIGH", "CRITICAL"]:
                    log_event("Sending notification to homeowner...", current_time)

            # Check unusual pattern: door left open for > 5 minutes
            if sensor.type == "door" and door_open_minutes.get(sensor.id, 0) > 5:
                pattern_alert = create_alert(
                    "MEDIUM",
                    f"COMFORT/PATTERN: {sensor.location} has been left open for {door_open_minutes[sensor.id]} minutes!",
                    sensor.id,
                    current_time,
                )
                trigger_alert(pattern_alert)

        # Check interconnected multi-sensor alerts
        combined_alerts = check_combined_alerts(
            triggered_security_ids, smoke_detected, high_temp_detected, current_time
        )
        for alert in combined_alerts:
            trigger_alert(alert)
            log_event("Sending emergency alert to homeowner and monitoring center...", current_time)

        if delay > 0 and minute < duration_minutes - 1:
            time.sleep(delay)

    print("\n" + "=" * 50)
    print("Simulation complete!")
    print("=" * 50)


# Main execution
if __name__ == "__main__":
    run_simulation(duration_minutes=3, system_mode=current_mode)
