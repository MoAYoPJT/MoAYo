import csv
import os

def convert_tsv_to_csv_utf8(input_path, output_path):
    """
    Reads a TSV file with 'cp949' encoding, converts it to CSV,
    and saves it as a new file with 'utf-8' encoding.

    Args:
        input_path (str): The path to the input TSV file.
        output_path (str): The path for the output CSV file.
    """
    try:
        with open(input_path, 'r', encoding='cp949') as infile, \
             open(output_path, 'w', encoding='utf-8', newline='') as outfile:

            tsv_reader = csv.reader(infile, delimiter='\t')
            csv_writer = csv.writer(outfile, delimiter=',')

            for row in tsv_reader:
                csv_writer.writerow(row)

        print(f"Successfully converted '{input_path}' to '{output_path}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    # Define the input and output file paths
    # Assumes the script is in the 'crawling' directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = 'data/법정동코드 전체자료.txt'
    output_file = 'data/region_code.csv'

    convert_tsv_to_csv_utf8(input_file, output_file)
