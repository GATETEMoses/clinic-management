from clinic_management.clinic_reporting.reports import list_records


def execute(filters=None):
	return list_records(
		"Clinic Lab Order",
		"ordered_on",
		[
			("patient", "Patient", "Link", "Clinic Patient"),
			("test_name", "Test Name", "Data"),
			("ordered_on", "Ordered On", "Date"),
			("status", "Status", "Data"),
		],
	)
