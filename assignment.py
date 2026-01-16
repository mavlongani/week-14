def create_permit_index(authorized_list):
    permit_index = {}
    for permit in authorized_list:
        permit_index[permit['plat_number']] = permit['owner_name']
    return permit_index

def scan_lot(permit_index, current_plates):
    authorized_plates = set(permit_index.keys())
    scanned_plates = set(current_plates)

    unused_permits = authorized_plates.difference(scanned_plates)
    violators = scanned_plates.difference(authorized_plates)

    return unused_permits, violators

def report_empty_spots(permit_index, unused_set):
    report = [
        f"EMPTY SPOT: Reserved for {permit_index[plate]} ({plate})"
        for plate in unused_set
    ]

    report.sort(key=lambda x: x.split("for ")[1])
    return report

permits = [
    {'plate_num': "ABC-123", 'owner_name': "Dr. House"},
    {'plate_num': "XYZ-789", 'owner_name': "Prof. X"},
    {'plate_num': "LMN-456", 'owner_name': "Sherlock"}
]

in_lot = ["ABC-123", "LMN-456", "BAD-CAR"]

permit_index = create_permit_index(permits)
unused, violators = scan_lot(permit_index, in_lot)
empty_spots = report_empty_spots(permit_index, unused)

print("Unused Permits:", unused)
print("Violators:", violators)
print("Empty Spot:")
for spot in empty_spots:
    print(spot)
