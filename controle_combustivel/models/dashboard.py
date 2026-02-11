# -*- coding: utf-8 -*-

from odoo import models, fields, api


class CombustivelDashboard(models.Model):
    _name = 'controle.combustivel.dashboard'
    _description = 'Dashboard de Controle de Combustível'
    _auto = False  # View SQL, não cria tabela

    # KPIs Principais
    total_abastecimentos = fields.Integer('Total de Abastecimentos', readonly=True)
    total_litros = fields.Float('Total de Litros', readonly=True)
    total_custo = fields.Float('Custo Total (R$)', readonly=True)
    media_valor_litro = fields.Float('Média Valor/Litro (R$)', readonly=True)

    # Agrupamentos
    veiculo_id = fields.Many2one('fleet.vehicle', 'Veículo', readonly=True)
    motorista_id = fields.Many2one('res.partner', 'Motorista', readonly=True)
    mes = fields.Char('Mês', readonly=True)
    ano = fields.Char('Ano', readonly=True)

    def init(self):
        """Cria a view SQL para o dashboard"""
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW controle_combustivel_dashboard AS (
                SELECT
                    row_number() OVER () as id,
                    COUNT(*) as total_abastecimentos,
                    SUM(litros) as total_litros,
                    SUM(valor_total) as total_custo,
                    AVG(valor_por_litro) as media_valor_litro,
                    veiculo_id,
                    motorista_id,
                    TO_CHAR(data_hora, 'YYYY-MM') as mes,
                    TO_CHAR(data_hora, 'YYYY') as ano
                FROM
                    controle_abastecimento
                WHERE
                    state = 'confirmado'
                GROUP BY
                    veiculo_id,
                    motorista_id,
                    TO_CHAR(data_hora, 'YYYY-MM'),
                    TO_CHAR(data_hora, 'YYYY')
            )
        """)


class AbastecimentoExtended(models.Model):
    """Extensão do model de abastecimento para facilitar gráficos"""
    _inherit = 'controle.abastecimento'

    mes_ano = fields.Char(
        string='Mês/Ano',
        compute='_compute_mes_ano',
        store=True
    )

    @api.depends('data_hora')
    def _compute_mes_ano(self):
        """Calcula o mês/ano para agrupamento em gráficos"""
        for record in self:
            if record.data_hora:
                record.mes_ano = record.data_hora.strftime('%m/%Y')
            else:
                record.mes_ano = False
