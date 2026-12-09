from datetime import datetime


# Generate a unique screenshot filename
def generate_screenshot_name(test_name):
    timestamp = datetime.now().strftime("%b-%d-%Y_%H-%M-%S-%f")

    return f"{test_name}_{timestamp}.png"