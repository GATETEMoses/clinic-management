from clinic_management.clinic_reporting.reports import list_records


def execute(filters=None):
	return list_records(
		"Clinic Appointment",
		"starts_at",
		[
			("patient", "Patient", "Link", "Clinic Patient"),
			("practitioner", "Practitioner", "Link", "User"),
			("starts_at", "Starts At", "Datetime"),
			("ends_at", "Ends At", "Datetime"),
			("status", "Status", "Data"),
		],
	)
