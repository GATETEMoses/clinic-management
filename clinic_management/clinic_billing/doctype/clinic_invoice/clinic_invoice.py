import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import cint, flt

from clinic_management.validation import validate_encounter_patient


class ClinicInvoice(Document):
	def validate(self):
		validate_encounter_patient(self.encounter, self.patient)
		if not self.items:
			frappe.throw(_("Add at least one invoice item."))
		precision = self.precision("total")
		for item in self.items:
			if cint(item.quantity) <= 0 or flt(item.rate) < 0:
				frappe.throw(_("Line {0} requires a positive quantity and a nonnegative rate.").format(item.idx))
			item.rate = flt(item.rate, precision)
			item.amount = flt(cint(item.quantity) * item.rate, precision)

		self.total = flt(sum(item.amount for item in self.items), precision)
		self.paid_amount = flt(self.paid_amount, precision)
		if not 0 <= self.paid_amount <= self.total:
			frappe.throw(_("Amount received must be between zero and the invoice total."))
		self.outstanding_amount = flt(self.total - self.paid_amount, precision)
		if not self.outstanding_amount:
			self.status = "Paid"
		elif self.paid_amount:
			self.status = "Partly Paid"
		else:
			self.status = "Unpaid"
