# -*- coding: utf-8 -*-

from odoo import models


class BaseImportImport(models.TransientModel):
    _inherit = "base_import.import"

    def _should_trim_empty_trailing_headers(self):
        return bool(self.res_model and self.res_model.startswith("external.file."))

    def parse_preview(self, options, count=10):
        res = super().parse_preview(options, count=count)
        if not isinstance(res, dict):
            return res
        if res.get("error") or not self._should_trim_empty_trailing_headers():
            return res

        headers = res.get("headers") or []
        if not headers:
            return res

        last_idx = None
        for idx, header in enumerate(headers):
            if header is None:
                continue
            if isinstance(header, str):
                if header.strip():
                    last_idx = idx
            else:
                last_idx = idx

        if last_idx is None:
            return res

        new_len = last_idx + 1
        if len(headers) > new_len:
            res["headers"] = headers[:new_len]

        preview = res.get("preview")
        if preview and len(preview) > new_len:
            res["preview"] = preview[:new_len]

        header_types = res.get("header_types")
        if isinstance(header_types, list) and len(header_types) > new_len:
            res["header_types"] = header_types[:new_len]

        matches = res.get("matches")
        if matches:
            trimmed = {idx: match for idx, match in matches.items() if idx < new_len}
            res["matches"] = trimmed or False

        return res
