from odoo import models


class IrBinary(models.AbstractModel):
    _inherit = "ir.binary"

    def _get_stream_from(self, *args, **kwargs):
        """ Odoo 20 builds the download name from the stored name and its extension, but it compares the extension in
        lower case: "ORDER.PDF" does not end in ".pdf", so nothing is cut off and ".pdf" is added a second time.
        Take that second extension off again. A file that really is called "a.pdf.pdf" keeps its name. """
        stream = super()._get_stream_from(*args, **kwargs)
        name = stream.download_name
        if name:
            stem, dot, extension = name.rpartition(".")
            if dot and stem.lower().endswith("." + extension.lower()) and not stem.endswith("." + extension):
                stream.download_name = stem
        return stream
