# dimensions_calculator.py

def calculate_package_dimensions(item_size):
    """
    Calculates hypothetical package dimensions (length, width, height)
    based on a single item_size input.

    The package is assumed to be slightly larger than the item.
    - Length: item_size + 2 units (for padding)
    - Width: item_size + 1 units
    - Height: item_size / 2 + 1 units
    """
    try:
        # Convert input to a float, in case it's entered as a decimal
        size = float(item_size)
        if size <= 0:
            return "Error: Item size must be a positive number."

        # Define the simple scaling logic
        package_length = size + 2.0
        package_width = size + 1.0
        package_height = (size / 2.0) + 1.0

        return {
            "Item Size": f"{size:.2f}",
            "Package Length": f"{package_length:.2f}",
            "Package Width": f"{package_width:.2f}",
            "Package Height": f"{package_height:.2f}"
        }

    except ValueError:
        return "Error: Invalid input. Please enter a numeric value for the item size."


if __name__ == "__main__":
    print("--- Package Dimensions Calculator ---")
    item_input = input("Enter the size of the item (e.g., side length in cm): ")

    result = calculate_package_dimensions(item_input)

    if isinstance(result, dict):
        print("\nCalculated Package Dimensions:")
        for key, value in result.items():
            print(f"{key}: {value} units")
    else:
        print(f"\n{result}")

# Example usage if run directly:
# Enter the size of the item (e.g., side length in cm): 10
# Calculated Package Dimensions:
# Item Size: 10.00 units
# Package Length: 12.00 units
# Package Width: 11.00 units
# Package Height: 6.00 units