from pathlib import Path
from datetime import datetime

SCREENSHOT_DIR = Path("screenshots")

# Create a folder for the specified page
def create_screenshot_folder(page_name):
    folder = SCREENSHOT_DIR / page_name
    folder.mkdir(parents=True, exist_ok=True)

    return folder

# Generate a unique screenshot filename
def generate_screenshot_name(test_name):
    timestamp = datetime.now().strftime("%b-%d-%Y_%H-%M-%S-%f")

    return f"{test_name}_{timestamp}.png"

# Capture and save screenshot
def take_screenshot(driver, test_name, page_name):
    folder = create_screenshot_folder(page_name)

    filename = generate_screenshot_name(test_name)
    filepath = folder / filename

    saved = driver.save_screenshot(str(filepath))

    if not saved:
        raise IOError("Failed to save screenshot.")

    return filepath

