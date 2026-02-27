from src.aeroplane_api import AeroplaneAPI
from src.aeroplane import Aeroplane
from src.json_saver import JSONSaver
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    sort_aeroplanes,
    get_top_aeroplanes,
    print_aeroplanes
)

def user_interaction():
    """Main function for user interaction via console."""
    api = AeroplaneAPI()
    json_saver = JSONSaver()
    aeroplanes = []

    print("Welcome to Airplane Tracker!")
    
    while True:
        print("\nMenu:")
        print("1. Search aircraft in a country")
        print("2. Filter by registration country")
        print("3. Filter by altitude range")
        print("4. Show top N by altitude")
        print("5. Save current results to file")
        print("6. Exit")
        
        choice = input("\nChoose an option (1-6): ")
        
        if choice == '1':
            country_name = input("Enter country name (e.g., Spain, Canada): ")
            print(f"Fetching data for {country_name}...")
            raw_data = api.get_aeroplanes(country_name)
            aeroplanes = Aeroplane.cast_to_object_list(raw_data)
            print(f"Found {len(aeroplanes)} aircraft.")
            print_aeroplanes(aeroplanes)
            
        elif choice == '2':
            if not aeroplanes:
                print("No data available. Search for a country first.")
                continue
            filter_words = input("Enter registration countries to filter (space separated): ").split()
            filtered = filter_aeroplanes(aeroplanes, filter_words)
            print_aeroplanes(filtered)
            
        elif choice == '3':
            if not aeroplanes:
                print("No data available. Search for a country first.")
                continue
            altitude_range = input("Enter altitude range (e.g., '1000 - 5000' or '5000'): ")
            ranged = get_aeroplanes_by_altitude(aeroplanes, altitude_range)
            print_aeroplanes(ranged)
            
        elif choice == '4':
            if not aeroplanes:
                print("No data available. Search for a country first.")
                continue
            try:
                top_n = int(input("Enter N for top results: "))
                sorted_planes = sort_aeroplanes(aeroplanes)
                top_planes = get_top_aeroplanes(sorted_planes, top_n)
                print_aeroplanes(top_planes)
            except ValueError:
                print("Invalid input for N.")
                
        elif choice == '5':
            if not aeroplanes:
                print("Nothing to save.")
                continue
            for plane in aeroplanes:
                json_saver.add_aeroplane(plane)
            print(f"Saved {len(aeroplanes)} aircraft to {json_saver.filename}")
            
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    user_interaction()
