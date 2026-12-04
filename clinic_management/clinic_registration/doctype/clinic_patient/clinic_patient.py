import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate, today


class ClinicPatient(Document):
	def validate(self):
		if self.date_of_birth and getdate(self.date_of_birth) > getdate(today()):
			frappe.throw(_("Date of birth cannot be in the future."))
