# sample_tracker.py
# A beginner-friendly CLI program to track lab samples
# Each sample has a code, type, and status (workflow stage)

# Import libraries we need
import json  # for saving and loading samples from a file

# Define a Sample class using OOP
class Sample:
    # List of valid statuses for a sample
    VALID_STATUSES = ["RECEIVED", "IN_ANALYSIS", "COMPLETED"]

    # Constructor: called when we create a new Sample object
    def __init__(self, code, sample_type):
        self.code = code          # sample code (e.g., S-0001)
        self.type = sample_type   # sample type (e.g., Blood, Urine)
        self.status = "RECEIVED"  # default starting status

    # Method to update the status of a sample
    def update_status(self, new_status):
        # Check if the new status is valid
        if new_status not in Sample.VALID_STATUSES:
            raise ValueError(f"{new_status} is not valid")

        # Ensure the workflow cannot go backwards
        current_index = Sample.VALID_STATUSES.index(self.status)
        new_index = Sample.VALID_STATUSES.index(new_status)
        if new_index < current_index:
            raise ValueError("Cannot go backwards in workflow")

        # Update the status
        self.status = new_status

# Function to save all samples to a file
def save_samples(samples, filename="samples.json"):
    # Convert the list of Sample objects into dictionaries
    data = [sample.__dict__ for sample in samples]

    # Open the file in write mode and save JSON data
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

# Function to load samples from a file
def load_samples(filename="samples.json"):
    try:
        # Open the file and load JSON data
        with open(filename) as f:
            data = json.load(f)

        # Convert dictionaries back into Sample objects
        return [Sample(d["code"], d["type"]) for d in data]

    # If the file does not exist, return an empty list
    except FileNotFoundError:
        return []

# Main function: handles the command-line interface
def main():
    # Load samples from the file when the program starts
    samples = load_samples()

    # Infinite loop to keep the program running until the user exits
    while True:
        # Show options to the user
        print("\nOptions:")
        print("1) Add Sample")
        print("2) List Samples")
        print("3) Update Sample Status")
        print("4) Exit")

        # Get user input
        choice = input("Choose an option: ")

        # Wrap everything in a try/except to catch errors
        try:
            # Option 1: Add a new sample
            if choice == "1":
                code = input("Enter sample code: ")       # e.g., S-0001
                sample_type = input("Enter sample type: ")  # e.g., Blood
                samples.append(Sample(code, sample_type))  # Create Sample and add to list
                print(f"Sample {code} added successfully!")

            # Option 2: List all samples
            elif choice == "2":
                if len(samples) == 0:
                    print("No samples found.")
                for s in samples:
                    # Print code, type, and current status
                    print(f"{s.code} - {s.type} - {s.status}")

            # Option 3: Update sample status
            elif choice == "3":
                code = input("Enter sample code to update: ")
                # Find the sample with the given code
                sample_to_update = None
                for s in samples:
                    if s.code == code:
                        sample_to_update = s
                        break

                # If not found, show an error
                if not sample_to_update:
                    print("Sample not found!")
                    continue

                # Get new status from user
                new_status = input("Enter new status (RECEIVED, IN_ANALYSIS, COMPLETED): ")
                # Update the status
                sample_to_update.update_status(new_status)
                print(f"Sample {code} status updated to {new_status}!")

            # Option 4: Exit the program
            elif choice == "4":
                # Save samples before exiting
                save_samples(samples)
                print("Goodbye!")
                break  # exit the loop

            # If user enters invalid option
            else:
                print("Invalid option! Please try again.")

        # Catch any errors (like invalid status) and display them
        except Exception as e:
            print(f"Error: {e}")

# Standard Python trick to run the main function
if __name__ == "__main__":
    main()