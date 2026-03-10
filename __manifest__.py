# -*- coding: utf-8 -*-
{
    'name': 'Sales Target Quantity',
    'version': '18.0.2.0.0',
    'category': 'Sales',
    'summary': 'Hierarchical sales teams with per-salesperson target quantities',
    'description': """
        - Adds parent/child hierarchy to Sales Teams (Regional → Sub-regional).
        - Adds a Target Quantity field (with configurable UoM) to Sales Teams.
        - Assigns individual Target Quantities to each salesperson in a team.
        - Target Quantity appears in the standard Sales Analysis report
          comparing team and member targets against actual quantities.
    """,
    'author': 'Top-Tech',
    'depends': ['sale'],
    'data': [
        'views/crm_team_member_views.xml',
        'views/crm_team_views.xml',
        'report/sale_report_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
