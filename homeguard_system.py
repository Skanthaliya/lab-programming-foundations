"""
Sarthak
HomeGuard Security System Simulator
Sarthak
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
        return reading_value == True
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
    sensor_type = sensor["type"]

    if system_mode == "AWAY":
        if sensor_type == "motion" and reading_value == True:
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
    alerts = []
    timestamp = datetime.now().strftime("%H:%M:%S")
    sensor_id = sensor["id"]
    location = sensor["location"]
    sensor_type = sensor["type"]

    # 1. Security alerts (motion/door in AWAY mode, door in SLEEP mode)
    if should_trigger_security_alert(sensor, reading_value, system_mode):
        if sensor_type == "motion":
            msg = f"SECURITY: Motion detected in {location} while in {system_mode} mode!"
        else:
            msg = f"SECURITY: {location} opened while in {system_mode} mode!"
        alerts.append(create_alert("HIGH", msg, sensor_id, timestamp))

    # 2. Safety alerts (temperature extremes and smoke, active in all modes)
    if sensor_type == "temperature":
        low_threshold = sensor["threshold"] if sensor.get("threshold") is not None else 35
        if reading_value < low_threshold:
            msg = f"SAFETY: {location} temperature is {reading_value}°F (frozen pipe risk)!"
            alerts.append(create_alert("CRITICAL", msg, sensor_id, timestamp))
        elif reading_value > 95:
            msg = f"SAFETY: {location} temperature is {reading_value}°F (equipment failure risk)!"
            alerts.append(create_alert("CRITICAL", msg, sensor_id, timestamp))
        # 3. Comfort notifications (only in HOME mode, when not already a safety extreme)
        elif system_mode == "HOME" and (reading_value < 65 or reading_value > 75):
            msg = f"COMFORT: {location} temperature is {reading_value}°F (outside 65-75°F comfort range)."
            alerts.append(create_alert("LOW", msg, sensor_id, timestamp))

    elif sensor_type == "smoke" and reading_value == "DETECTED":
        msg = f"SAFETY: Smoke detected in {location} (fire risk)!"
        alerts.append(create_alert("CRITICAL", msg, sensor_id, timestamp))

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
        self.current_value = generate_reading(self.to_dict())
        return self.current_value

    def isAbnormal(self):
        """
        Checks if the current reading is abnormal.

        Returns:
        - True if the reading is abnormal, False otherwise
        """
        return is_abnormal_reading(self.to_dict(), self.current_value)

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
def run_simulation(duration_minutes=5, system_mode="AWAY", delay=0.5):
    """
    Runs the HomeGuard security system simulation.

    Parameters:
    - duration_minutes: How long to run the simulation (default: 5 minutes)
    - system_mode: System mode (HOME, AWAY, SLEEP)
    - delay: Seconds to pause between simulated minutes (default: 0.5)
    """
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

        security_triggers_this_minute = 0

        # Read all sensors
        for sensor in sim_sensors:
            reading = sensor.read()

            # Display the reading
            if sensor.type == "temperature":
                status = "Normal" if 65 <= reading <= 75 else "Abnormal"
                print(f"[READING] {sensor.location} Temperature: {reading}°F ({status})")
            elif sensor.type == "motion":
                status = "DETECTED" if reading else "No activity"
                print(f"[READING] {sensor.location} Motion: {status}")
            elif sensor.type == "door":
                print(f"[READING] {sensor.location}: {reading}")
                if reading == "OPEN":
                    door_open_minutes[sensor.id] = door_open_minutes.get(sensor.id, 0) + 1
                else:
                    door_open_minutes[sensor.id] = 0
            elif sensor.type == "smoke":
                print(f"[READING] {sensor.location} Smoke: {reading}")

            # Process the reading and trigger alerts if needed
            sensor_dict = sensor.to_dict()
            alerts = process_reading(sensor_dict, reading, system_mode)

            if should_trigger_security_alert(sensor_dict, reading, system_mode):
                security_triggers_this_minute += 1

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

        # Check multiple security sensors triggered simultaneously
        if security_triggers_this_minute >= 2:
            breakin_alert = create_alert(
                "CRITICAL",
                "SECURITY: Multiple sensors triggered simultaneously - possible break-in!",
                "SYSTEM",
                current_time,
            )
            trigger_alert(breakin_alert)
            log_event("Sending emergency alert to homeowner and monitoring center...", current_time)

        if delay > 0 and minute < duration_minutes - 1:
            time.sleep(delay)

    print("\n" + "=" * 50)
    print("Simulation complete!")
    print("=" * 50)


# Main execution
if __name__ == "__main__":
    run_simulation(duration_minutes=3, system_mode="AWAY")
