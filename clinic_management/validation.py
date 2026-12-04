import frappe
from frappe import _


def validate_encounter_patient(encounter, patient):
	if encounter and frappe.db.get_value("Clinic Encounter", encounter, "patient") != patient:
		frappe.throw(_("The encounter must belong to the selected patient."))
