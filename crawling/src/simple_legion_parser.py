import csv
import os

# Define input and output file names
input_filename = 'data/region_code.csv'
output_filename = 'data/region_code_processed.csv'

# Check if the input file exists
if not os.path.exists(input_filename):
    print(f"Error: Input file '{input_filename}' not found.")
    print("Please make sure the file is in the same directory as the script.")
else:
    try:
        # A set to store the modified region names we have already written
        processed_names = set()
        
        # Open the input and output files
        # Use encoding 'utf-8' for Korean characters
        with open(input_filename, mode='r', encoding='utf-8') as infile, \
             open(output_filename, mode='w', encoding='utf-8', newline='') as outfile:
            
            # Create CSV reader and writer objects
            reader = csv.reader(infile)
            writer = csv.writer(outfile)
            
            # Read and write the header row
            header = next(reader)
            writer.writerow(header)
            
            # Process each row in the input file
            processed_count = 0
            filtered_count = 0
            duplicate_count = 0
            
            for row in reader:
                # Ensure the row has at least 3 columns
                if len(row) >= 3:
                    region_code = row[0]
                    region_name = row[1]
                    status = row[2]
                    
                    # 1. Filter: Keep only rows that are NOT "폐지"
                    if status.strip() != '폐지':
                        # 2. Modify: Keep only up to the second word of the region name
                        words = region_name.split()
                        modified_name = " ".join(words[:2])
                        
                        # 3. Check for Duplicates: Only write if we haven't seen this modified name before
                        if modified_name not in processed_names:
                            # Create the new row
                            new_row = [region_code, modified_name, status]
                            
                            # Add any extra columns back (if they exist)
                            new_row.extend(row[3:])
                            
                            # Write the processed row to the output file
                            writer.writerow(new_row)
                            
                            # Add the new name to our set
                            processed_names.add(modified_name)
                            processed_count += 1
                        else:
                            duplicate_count += 1
                    else:
                        filtered_count += 1
                else:
                    print(f"Skipping malformed row: {row}")

        print(f"Processing complete.")
        print(f"Processed and kept {processed_count} unique rows.")
        print(f"Filtered out {filtered_count} '폐지' rows.")
        print(f"Skipped {duplicate_count} duplicate rows after processing.")
        print(f"Output saved to '{output_filename}'")

    except Exception as e:
        print(f"An error occurred: {e}")

