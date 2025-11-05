import time
import csv  # Added for CSV writing
import os   # Added to check if file exists
from selenium import webdriver
from selenium.webdriver.common.by import By

# Import the loader from your other script to reuse the logic
from sourcesite_pattern import NoticeUrlLoader

# --- Configuration for CSV Output ---
OUTPUT_CSV_FILE = 'center_elements_report.csv'
CSV_HEADER = ['URL', 'Center_Tag', 'Center_ID', 'Center_Class', 'Parent_Tag', 'Parent_ID', 'Parent_Class']
# ------------------------------------

def find_element_and_container_at_center(url):
    """
    Uses Selenium to open a URL, find the element at the center
    of the screen, find its parent container, and save to CSV.
    """
    
    # Set up the Chrome driver
    # Modern Selenium can often manage this automatically.
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    print(f"Opening {url} in a new Chrome window...")
    try:
        driver = webdriver.Chrome()
    except Exception as e:
        print(f"Error starting Selenium. Do you have Chrome installed?")
        print(f"Full error: {e}")
        return

    try:
        # Open the URL
        driver.get(url)
        
        # Give the page a moment to load and render
        time.sleep(3) 

        # --- Find Center Coordinates ---
        
        # Get the size of the browser's "viewport" (the visible area)
        viewport_size = driver.execute_script(
            "return { width: window.innerWidth, height: window.innerHeight };"
        )
        
        width = viewport_size['width']
        height = viewport_size['height']
        
        # Calculate the center (x, y)
        center_x = width / 2
        center_y = height / 10 * 9

        print(f"Browser viewport size: {width}w x {height}h")
        print(f"Calculated center point: ({center_x}, {center_y})")

        # --- Find Element at Center ---
        
        # Execute JavaScript to find the element at that point
        # This 'element_at_center' is a Selenium WebElement object
        element_at_center = driver.execute_script(
            f"return document.elementFromPoint({center_x}, {center_y});"
        )

        if not element_at_center:
            print("No element was found at the center of the screen.")
            return

        # --- Find the Container (Parent) ---
        
        # Now that we have the element, we can find its parent
        # The XPath "./.." is a universal way to select the parent element
        try:
            parent_container = element_at_center.find_element(By.XPATH, "./..")
        except Exception:
            print("Element at center did not have a parent (it might be the <html> tag).")
            parent_container = None

        # --- Print Results ---
        
        print("\n--- Results ---")
        
        # Get details from the element at the center
        center_tag = element_at_center.tag_name
        center_class = element_at_center.get_attribute('class') or "No class"
        center_id = element_at_center.get_attribute('id') or "No ID"
        print(f"Element at Center:")
        print(f"  Tag:   {center_tag}")
        print(f"  ID:    {center_id}")
        print(f"  Class: {center_class}")

        # Initialize parent details
        parent_tag = 'N/A'
        parent_class = 'N/A'
        parent_id = 'N/A'

        if parent_container:
            # Get details from the parent container
            parent_tag = parent_container.tag_name
            parent_class = parent_container.get_attribute('class') or "No class"
            parent_id = parent_container.get_attribute('id') or "No ID"
            print(f"\nParent 'Container':")
            print(f"  Tag:   {parent_tag}")
            print(f"  ID:    {parent_id}")
            print(f"  Class: {parent_class}")
        
        # --- Write to CSV ---
        # Assemble the data row
        data_row = [url, center_tag, center_id, center_class, parent_tag, parent_id, parent_class]
        
        # Check if the CSV file already exists
        file_exists = os.path.isfile(OUTPUT_CSV_FILE)
        
        try:
            # Open file in append mode ('a')
            # newline='' is important for csv writer
            # encoding='utf-8' handles special characters
            with open(OUTPUT_CSV_FILE, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                
                # Write header only if file is new
                if not file_exists:
                    writer.writerow(CSV_HEADER)
                    
                # Write the data row
                writer.writerow(data_row)
            print(f"\nSuccessfully appended results to {OUTPUT_CSV_FILE}")
        except Exception as e:
            print(f"\n[!] Error writing to CSV file: {e}")

    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        # Important: Close the browser window
        print("\nClosing browser.")
        driver.quit()

if __name__ == "__main__":
    # --- Load URLs from local_sites.csv ---
    loader = NoticeUrlLoader()
    if loader.load_csv_data():
        # extract_notice_urls() returns a list of dictionaries
        all_urls_info = loader.extract_notice_urls()

        if not all_urls_info:
            print("No notice URLs could be extracted from the CSV file.")
        else:
            print(f"Found {len(all_urls_info)} URLs. Starting analysis...")
            # Loop through each URL info dictionary from the CSV
            # For demonstration, let's just check the first 5.
            # You can remove the '[:5]' slice to process all URLs.
            for url_info in all_urls_info[:5]:
                url_to_check = url_info['notice_url']
                find_element_and_container_at_center(url_to_check)
                time.sleep(2) # Small delay between opening browser windows
    else:
        print("Failed to load data from CSV. Please check the file path and format.")
