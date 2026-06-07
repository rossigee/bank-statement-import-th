{
    'name': 'Import Siam Commercial Bank Statement',
    'category': 'Banking addons',
    'version': '16.0.1.0.1',
    'license': 'AGPL-3',
    'author': 'Ross Golder',
    'website': "https://www.golder.org",
    'depends': [
        'account_statement_import_base',
    ],
    'data': [
        'views/account_statement_import.xml',
    ],
    'installable': True,
}
