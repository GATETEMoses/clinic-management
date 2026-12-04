import frappe
from frappe.tests.utils import FrappeTestCase


class TestClinicStockMovement(FrappeTestCase):
	def test_stock_receipt_dispense_and_cancellation(self):
		patient = frappe.get_doc({"doctype": "Clinic Patient", "full_name": "Pharmacy Test Patient"}).insert()
		item = frappe.get_doc(
			{"doctype": "Clinic Pharmacy Item", "item_name": "Test Item", "stock_unit": "Unit"}
		).insert()
		receipt = frappe.new_doc("Clinic Stock Movement")
		receipt.item = item.name
		receipt.movement_type = "Receipt"
		receipt.quantity = 5
		receipt.insert().submit()

		dispense = frappe.new_doc("Clinic Stock Movement")
		dispense.item = item.name
		dispense.movement_type = "Dispense"
		dispense.quantity = 6
		dispense.patient = patient.name
		dispense.insert()
		with self.assertRaises(frappe.ValidationError):
			dispense.submit()
		self.assertEqual(item.reload().stock_quantity, 5)

		dispense.reload()
		dispense.quantity = 2
		dispense.submit()
		self.assertEqual(item.reload().stock_quantity, 3)
		dispense.cancel()
		self.assertEqual(item.reload().stock_quantity, 5)
