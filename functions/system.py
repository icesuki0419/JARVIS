import psutil
import platform


def get_battery_status():
    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information is unavailable, sir."

    percent = round(battery.percent)

    if battery.power_plugged:
        return (
            f"Battery level is {percent} percent. "
            "The system is connected to power, sir."
        )

    return f"Battery level is {percent} percent, sir."


def get_system_status():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent

    return (
        f"System diagnostics complete, sir. "
        f"CPU usage is {cpu} percent. "
        f"Memory usage is {memory} percent."
    )


def get_system_info():
    system = platform.system()
    processor = platform.machine()

    return (
        f"Operating system: {system}. "
        f"Processor architecture: {processor}."
    )