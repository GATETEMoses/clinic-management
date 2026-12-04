from clinic_management.clinic_reporting.reports import list_records


def execute(filters=None):
	return list_records(
		"Clinic Pharmacy Item",
		"item_name",
		[
			("item_name", "Item Name", "Data"),
			("stock_unit", "Stock Unit", "Data"),
			("stock_quantity", "Stock on Hand", "Float"),
		],
	)
