# Download Names: No Second Extension after an Upper-Case One

Odoo 20 offers a file that is stored as `PO5810955224.PDF` for download as `PO5810955224.PDF.pdf`. Purchasing systems
such as SAP write their PDFs with an upper-case extension, so this shows on most purchase orders attached to
quotations and orders, and a file that is downloaded and attached again keeps the doubled name for good.

The cause is in `ir.binary._get_stream_from` (module `base`): it determines the extension in lower case (`.pdf`),
tries to cut exactly that off the stored name, finds nothing to cut in `...PDF`, and then appends `.pdf`.

With this module the download name is the stored name. Nothing is renamed in the database, and files without an
extension still get the one that fits their content, as Odoo does it.

## Tests

`odoo-bin -d <test database> -u base_download_extension_case --test-tags /base_download_extension_case --stop-after-init`
