import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import now_datetime

from clinic_management.validation import validate_encounter_patient


class ClinicLabOrder(Document):
	def validate(self):
		validate_encounter_patient(self.encounter, self.patient)
		if not (self.result or "").strip():
			if self.status == "Completed":
				frappe.throw(_("Enter a result before completing the lab order."))
			self.result_recorded_by = None
			self.result_recorded_at = None
			return

		previous = self.get_doc_before_save()
		if previous and previous.result == self.result:
			self.result_recorded_by = previous.result_recorded_by
			self.result_recorded_at = previous.result_recorded_at
		else:
			self.result_recorded_by = frappe.session.user
			self.result_recorded_at = now_datetime()
