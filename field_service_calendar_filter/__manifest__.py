# -*- coding: utf-8 -*-
{
    'name': 'Project/FSM Calendar Assignee Filter',
    'version': '18.0.0.1',
    'summary': 'FSM Calendar View',
    'description': '''
        Calendar View 'Assigned To' Filter
    ''',
    'depends': ['industry_fsm'],
    'data': [
        'security/ir.model.access.csv',
        'views/fsm_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'application': True,
}