import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt

from clinic_management.validation import validate_encounter_patient


class ClinicStockMovement(Document):
	def validate(self):
		self.quantity = flt(self.quantity, self.precision("quantity"))
		if self.quantity <= 0:
			frappe.throw(_("Quantity must be greater than zero."))
		if self.movement_type == "Dispense" and not self.patient:
			frappe.throw(_("Select a patient when dispensing stock."))
		validate_encounter_patient(self.encounter, self.patient)

	def before_submit(self):
		self.update_stock()

	def before_cancel(self):
		previous = self.get_doc_before_save()
		fields = ("item", "movement_type", "quantity", "posting_date", "patient", "encounter", "remarks")
		for fieldname in fields:
			self.set(fieldname, previous.get(fieldname))
		self.update_stock(reverse=True)

	def update_stock(self, reverse=False):
		quantity = self.quantity if self.movement_type == "Receipt" else -self.quantity
		if reverse:
			quantity = -quantity
		balance = frappe.db.get_value("Clinic Pharmacy Item", self.item, "stock_quantity", for_update=True)
		new_balance = flt(flt(balance) + quantity, self.precision("quantity"))
		if new_balance < 0:
			frappe.throw(_("This stock movement would bring stock below zero."))
		frappe.db.set_value("Clinic Pharmacy Item", self.item, "stock_quantity", new_balance)
