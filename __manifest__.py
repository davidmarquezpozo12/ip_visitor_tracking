{
    'name': 'IP Visitor Tracking',
    'version': '1.0',
    'summary': 'Seguimiento de visitantes mediante geolocalización IP',
    'description': 'Módulo para registrar la geolocalización de visitantes usando la API ipgeolocation.',
    'author': 'David Márquez Pozo',
    'category': 'Website',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/visitor_view.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'icon': '/ip_visitor_tracking/static/description/icon58.png',
}
