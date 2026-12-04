import frappe
from frappe import _


def list_records(doctype, sort_field, fields, filters=None):
	columns = [{"fieldname": "name", "label": _("Record"), "fieldtype": "Link", "options": doctype}]
	for fieldname, label, fieldtype, *options in fields:
		column = {"fieldname": fieldname, "label": _(label), "fieldtype": fieldtype}
		if options:
			column["options"] = options[0]
		columns.append(column)

	data = frappe.get_list(
		doctype,
		fields=[column["fieldname"] for column in columns],
		filters=filters or {},
		order_by=f"{sort_field} desc, name desc",
		limit_page_length=0,
	)
	return columns, data
