# -*- coding: utf-8 -*-
{
    'name': 'Controle de Combustível',
    'version': '19.0.1.0.0',
    'category': 'Operations',
    'summary': 'Módulo para controle de abastecimento e estoque de combustível',
    'description': """
        Controle de Combustível
        =======================
        Este módulo permite:
        * Registrar abastecimentos de equipamentos/veículos
        * Controlar estoque de combustível (tanque de 6.000L)
        * Gerenciar permissões por perfil (Motorista, Analista, Administrador)
        * Calcular automaticamente o valor total dos abastecimentos
        * Integração com equipamentos cadastrados no Odoo
        * Dashboard com gráficos e KPIs
        * Análise multidimensional com pivot tables
    """,
    'author': 'Teste Prático - Machado Pré-Moldados',
    'website': 'https://machadoerp.com.br',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'fleet',  # Para integração com equipamentos/placas
    ],
    'data': [
        # Security
        'security/combustivel_security.xml',
        'security/ir.model.access.csv',

        # Data
        'data/estoque_combustivel_data.xml',

        # Views
        'views/abastecimento_views.xml',
        'views/estoque_combustivel_views.xml',
        'views/dashboard_views.xml',
        'views/menu_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
