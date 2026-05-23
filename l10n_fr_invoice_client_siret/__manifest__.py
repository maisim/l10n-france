# Copyright 2026 Ctrl-a
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0)

{
    "name": "France Invoice Client SIRET",
    "summary": "Display client SIRET on outgoing invoice PDF",
    "version": "16.0.1.0.0",
    "development_status": "Alpha",
    "category": "Accounting/Localizations",
    "website": "https://github.com/OCA/l10n-france",
    "author": "Ctrl-a, Odoo Community Association (OCA)",
    "license": "LGPL-3",
    "application": False,
    "installable": True,
    "depends": ["l10n_fr"],
    "data": [
        "views/report_invoice.xml",
    ],
}
