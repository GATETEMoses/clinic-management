import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import get_datetime


class ClinicAppointment(Document):
	def validate(self):
		if not self.starts_at or not self.ends_at:
			frappe.throw(_("Enter a start and end time."))
		if get_datetime(self.ends_at) <= get_datetime(self.starts_at):
			frappe.throw(_("The appointment must end after it starts."))

		encounter = frappe.db.get_value(
			"Clinic Encounter", {"appointment": self.name}, ["patient", "practitioner"], as_dict=True
		)
		if encounter and (
			self.status in ("Cancelled", "No Show")
			or (self.patient, self.practitioner) != (encounter.patient, encounter.practitioner)
		):
			frappe.throw(_("The appointment is linked to an encounter."))

		if self.status in ("Cancelled", "No Show"):
			return

		# Serialize bookings for this practitioner before checking the time range.
		frappe.db.get_value("User", self.practitioner, "name", for_update=True)
		overlap = frappe.db.get_value(
			"Clinic Appointment",
			{
				"name": ["!=", self.name or ""],
				"practitioner": self.practitioner,
				"status": ["not in", ["Cancelled", "No Show"]],
				"starts_at": ["<", self.ends_at],
				"ends_at": [">", self.starts_at],
			},
			"name",
			for_update=True,
		)
		if overlap:
			frappe.throw(_("The practitioner already has an appointment during this time."))
