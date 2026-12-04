import frappe
from frappe.tests.utils import FrappeTestCase


class TestClinicInvoice(FrappeTestCase):
	def test_invoice_calculates_balance_and_payment_status(self):
		patient = frappe.get_doc({"doctype": "Clinic Patient", "full_name": "Billing Test Patient"}).insert()
		invoice = frappe.new_doc("Clinic Invoice")
		invoice.patient = patient.name
		invoice.currency = frappe.db.get_value("Currency", {}, "name")
		invoice.append("items", {"description": "Visit", "quantity": 2, "rate": 25})
		invoice.paid_amount = 10
		invoice.insert()

		self.assertEqual(invoice.total, 50)
		self.assertEqual(invoice.outstanding_amount, 40)
		self.assertEqual(invoice.status, "Partly Paid")
		invoice.paid_amount = 50
		invoice.save()
		self.assertEqual(invoice.outstanding_amount, 0)
		self.assertEqual(invoice.status, "Paid")
