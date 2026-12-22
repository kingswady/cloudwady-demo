from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestCustomerSince(TransactionCase):
    def test_the_date_is_kept(self):
        partner = self.env["res.partner"].create({"name": "k4t7z2", "customer_since": "2026-12-22"})
        self.assertEqual(str(partner["customer_since"]), "2026-12-22")
