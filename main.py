from src.extract import extract_data
from src.transform import transform_data

def main():
    try:
        raw_data = extract_data("hotel_bookings_updated_2024.csv")
    except FileNotFoundError:
        print('ERROR: CSV file not found. Please verify the filename and location')
        return
    
    cleaned = transform_data(raw_data)

    print(f'Rows before cleaning: {len(raw_data)}')
    print(f'Rows after cleaning: {len(cleaned)}')

if __name__ == '__main__':
    cleaned_df = main()

# assignment to make my log file record errors that I got during the first run in a file