def get_positive_integer(message):
    while True:
        try:
            number = int(input(message))
            if number > 0:
                return number
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")


def get_positive_number(message):
    while True:
        try:
            number = float(input(message))
            if number > 0:
                return number
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


print("CAMPUS LAB BACKUP ESTIMATOR")

number_of_files = get_positive_integer("Enter the number of files: ")
total_size_mb = 0

for file_number in range(1, number_of_files + 1):
    file_size = get_positive_number("Enter the size of file " + str(file_number) + " in MB: ")
    total_size_mb = total_size_mb + file_size

available_storage_gb = get_positive_number("Enter available storage in GB: ")
speed_mbps = get_positive_number("Enter transfer speed in Mbps: ")

available_storage_mb = available_storage_gb * 1024
time_seconds = (total_size_mb * 8) / speed_mbps

print("\nBACKUP SUMMARY")
print("Total backup size:", format(total_size_mb, ".2f"), "MB")
print("Available storage:", format(available_storage_mb, ".2f"), "MB")
print("Estimated transfer time:", format(time_seconds, ".2f"), "seconds")

if total_size_mb <= available_storage_mb:
    remaining_storage = available_storage_mb - total_size_mb
    print("Result: The backup fits in the available storage.")
    print("Remaining storage:", format(remaining_storage, ".2f"), "MB")

    if remaining_storage <= available_storage_mb * 0.20:
        print("Warning: Less than or equal to 20% of the storage will remain.")
    else:
        print("Storage level: There is a reasonable amount of space left.")
else:
    print("Result: The backup does not fit in the available storage.")
    print("Please use a larger storage space or reduce the backup size.")
