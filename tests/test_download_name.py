from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestDownloadName(TransactionCase):

    def name_of(self, stored):
        attachment = self.env["ir.attachment"].create({"name": stored, "raw": b"%PDF-1.4 test", "mimetype": "application/pdf"})
        return self.env["ir.binary"]._get_stream_from(attachment).download_name

    def test_upper_case_extension_is_not_doubled(self):
        self.assertEqual(self.name_of("PO5810955224.PDF"), "PO5810955224.PDF")
        self.assertEqual(self.name_of("Scan.Pdf"), "Scan.Pdf")

    def test_other_names_stay_as_odoo_makes_them(self):
        self.assertEqual(self.name_of("order.pdf"), "order.pdf")
        self.assertEqual(self.name_of("a.pdf.pdf"), "a.pdf.pdf")
        self.assertEqual(self.name_of("order"), "order.pdf")
