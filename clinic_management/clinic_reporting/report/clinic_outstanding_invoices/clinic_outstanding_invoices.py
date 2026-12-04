from clinic_management.clinic_reporting.reports import list_records


def execute(filters=None):
	return list_records(
		"Clinic Invoice",
		"invoice_date",
		[
			("patient", "Patient", "Link", "Clinic Patient"),
			("invoice_date", "Invoice Date", "Date"),
			("currency", "Currency", "Link", "Currency"),
			("total", "Total", "Currency", "currency"),
			("outstanding_amount", "Outstanding", "Currency", "currency"),
		],
		filters={"outstanding_amount": [">", 0]},
	)
