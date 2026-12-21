{
    "name": "Servicio Técnico (práctica)",
    "summary": "Órdenes de servicio técnico para clientes. Módulo de práctica del curso Ciclo de Desarrollo con IA.",
    "version": "17.0.1.1.0",
    "category": "Services",
    "author": "Senpai Academy",
    "license": "LGPL-3",
    "depends": ["base", "mail"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "data/sequence.xml",
        "views/service_order_views.xml",
        "views/garantia_views.xml",
        "views/menus.xml",
    ],
    "installable": True,
    "application": True,
}
