import frappe
from frappe.model.document import Document


class ClinicPharmacyItem(Document):
	def before_save(self):
		if self.is_new():
			self.stock_quantity = 0
		else:
			self.stock_quantity = frappe.db.get_value(self.doctype, self.name, "stock_quantity", for_update=True)
