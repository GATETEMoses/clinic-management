import frappe
from frappe.tests.utils import FrappeTestCase


class TestClinicAppointment(FrappeTestCase):
	def test_overlapping_appointments_are_rejected(self):
		patient = frappe.get_doc({"doctype": "Clinic Patient", "full_name": "Scheduling Test Patient"}).insert()
		appointment = frappe.new_doc("Clinic Appointment")
		appointment.patient = patient.name
		appointment.practitioner = "Administrator"
		appointment.starts_at = "2099-01-01 09:00:00"
		appointment.ends_at = "2099-01-01 10:00:00"
		appointment.insert()

		overlap = frappe.copy_doc(appointment)
		overlap.starts_at = "2099-01-01 09:30:00"
		overlap.ends_at = "2099-01-01 10:30:00"
		with self.assertRaises(frappe.ValidationError):
			overlap.insert()

		appointment.status = "Cancelled"
		appointment.save()
		frappe.copy_doc(overlap).insert()
