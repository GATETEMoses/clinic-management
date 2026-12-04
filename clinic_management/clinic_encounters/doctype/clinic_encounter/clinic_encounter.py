import frappe
from frappe import _
from frappe.model.document import Document


class ClinicEncounter(Document):
	def validate(self):
		previous = self.get_doc_before_save()
		if previous and previous.patient != self.patient:
			frappe.throw(_("The patient on an existing encounter cannot be changed."))
		if not self.appointment:
			return

		appointment = frappe.db.get_value(
			"Clinic Appointment",
			self.appointment,
			["patient", "practitioner", "status"],
			as_dict=True,
			for_update=True,
		)
		if appointment.patient != self.patient or appointment.practitioner != self.practitioner:
			frappe.throw(_("The patient and practitioner must match the appointment."))
		if appointment.status in ("Cancelled", "No Show"):
			frappe.throw(_("An encounter requires an appointment that is active or completed."))
