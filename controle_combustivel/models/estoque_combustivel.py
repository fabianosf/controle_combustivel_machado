# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class EstoqueCombustivel(models.Model):
    _name = 'controle.estoque.combustivel'
    _description = 'Estoque de Combustível'
    _rec_name = 'descricao'

    descricao = fields.Char(
        string='Descrição',
        required=True,
        default='Tanque Principal de Combustível'
    )

    capacidade_maxima = fields.Float(
        string='Capacidade Máxima (L)',
        required=True,
        default=6000.0,
        digits=(10, 2),
        help='Capacidade máxima do tanque em litros'
    )

    estoque_atual = fields.Float(
        string='Estoque Atual (L)',
        required=True,
        default=0.0,
        digits=(10, 2),
        help='Quantidade atual de combustível no tanque'
    )

    estoque_minimo = fields.Float(
        string='Estoque Mínimo (L)',
        default=500.0,
        digits=(10, 2),
        help='Nível mínimo de segurança do estoque'
    )

    percentual_ocupacao = fields.Float(
        string='Percentual de Ocupação (%)',
        compute='_compute_percentual_ocupacao',
        store=True,
        digits=(5, 2),
        help='Percentual do tanque que está ocupado'
    )

    estado_estoque = fields.Selection([
        ('critico', 'Crítico'),
        ('baixo', 'Baixo'),
        ('normal', 'Normal'),
        ('alto', 'Alto'),
        ('cheio', 'Cheio')
    ], string='Estado do Estoque', compute='_compute_estado_estoque', store=True)

    # Histórico de entradas
    entrada_ids = fields.One2many(
        'controle.entrada.combustivel',
        'estoque_id',
        string='Entradas'
    )

    # Total de entradas e saídas (para relatórios)
    total_entradas = fields.Float(
        string='Total de Entradas (L)',
        compute='_compute_totais',
        digits=(10, 2)
    )

    total_saidas = fields.Float(
        string='Total de Saídas (L)',
        compute='_compute_totais',
        digits=(10, 2)
    )

    company_id = fields.Many2one(
        'res.company',
        string='Empresa',
        default=lambda self: self.env.company
    )

    @api.depends('estoque_atual', 'capacidade_maxima')
    def _compute_percentual_ocupacao(self):
        """Calcula o percentual de ocupação do tanque"""
        for record in self:
            if record.capacidade_maxima > 0:
                record.percentual_ocupacao = (record.estoque_atual / record.capacidade_maxima) * 100
            else:
                record.percentual_ocupacao = 0.0

    @api.depends('estoque_atual', 'estoque_minimo', 'capacidade_maxima')
    def _compute_estado_estoque(self):
        """Define o estado do estoque baseado nos níveis"""
        for record in self:
            percentual = record.percentual_ocupacao

            if percentual >= 95:
                record.estado_estoque = 'cheio'
            elif percentual >= 60:
                record.estado_estoque = 'alto'
            elif percentual >= 30:
                record.estado_estoque = 'normal'
            elif percentual >= 10:
                record.estado_estoque = 'baixo'
            else:
                record.estado_estoque = 'critico'

    @api.depends('entrada_ids', 'entrada_ids.litros')
    def _compute_totais(self):
        """Calcula totais de entradas e saídas"""
        for record in self:
            record.total_entradas = sum(record.entrada_ids.mapped('litros'))

            # Total de saídas = abastecimentos confirmados
            abastecimentos = self.env['controle.abastecimento'].search([
                ('state', '=', 'confirmado')
            ])
            record.total_saidas = sum(abastecimentos.mapped('litros'))

    @api.constrains('estoque_atual', 'capacidade_maxima')
    def _check_estoque(self):
        """Valida se o estoque não excede a capacidade"""
        for record in self:
            if record.estoque_atual < 0:
                raise ValidationError('O estoque atual não pode ser negativo!')

            if record.estoque_atual > record.capacidade_maxima:
                raise ValidationError(
                    f'O estoque atual ({record.estoque_atual:.2f}L) não pode exceder '
                    f'a capacidade máxima ({record.capacidade_maxima:.2f}L)!'
                )

    @api.constrains('capacidade_maxima')
    def _check_capacidade(self):
        """Valida se a capacidade é positiva"""
        for record in self:
            if record.capacidade_maxima <= 0:
                raise ValidationError('A capacidade máxima deve ser maior que zero!')

    def action_adicionar_entrada(self):
        """Abre wizard para adicionar entrada manual de combustível"""
        return {
            'name': 'Adicionar Entrada de Combustível',
            'type': 'ir.actions.act_window',
            'res_model': 'controle.entrada.combustivel',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_estoque_id': self.id,
            }
        }


class EntradaCombustivel(models.Model):
    _name = 'controle.entrada.combustivel'
    _description = 'Entrada de Combustível'
    _order = 'data_entrada desc'

    name = fields.Char(
        string='Número',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: 'Novo'
    )

    estoque_id = fields.Many2one(
        'controle.estoque.combustivel',
        string='Estoque',
        required=True,
        ondelete='cascade'
    )

    data_entrada = fields.Datetime(
        string='Data de Entrada',
        required=True,
        default=fields.Datetime.now
    )

    litros = fields.Float(
        string='Litros',
        required=True,
        digits=(10, 2),
        help='Quantidade de litros que entrou no estoque'
    )

    valor_unitario = fields.Float(
        string='Valor Unitário (R$)',
        digits=(10, 2),
        help='Preço por litro na compra'
    )

    valor_total = fields.Float(
        string='Valor Total (R$)',
        compute='_compute_valor_total',
        store=True,
        digits=(10, 2)
    )

    fornecedor_id = fields.Many2one(
        'res.partner',
        string='Fornecedor',
        help='Fornecedor do combustível'
    )

    nota_fiscal = fields.Char(
        string='Nota Fiscal',
        help='Número da nota fiscal de compra'
    )

    observacoes = fields.Text(string='Observações')

    state = fields.Selection([
        ('rascunho', 'Rascunho'),
        ('confirmado', 'Confirmado'),
        ('cancelado', 'Cancelado')
    ], string='Status', default='rascunho', required=True)

    company_id = fields.Many2one(
        'res.company',
        string='Empresa',
        default=lambda self: self.env.company
    )

    @api.depends('litros', 'valor_unitario')
    def _compute_valor_total(self):
        """Calcula o valor total da entrada"""
        for record in self:
            record.valor_total = record.litros * record.valor_unitario

    @api.constrains('litros')
    def _check_litros(self):
        """Valida se a quantidade de litros é positiva"""
        for record in self:
            if record.litros <= 0:
                raise ValidationError('A quantidade de litros deve ser maior que zero!')

    @api.model_create_multi
    def create(self, vals_list):
        """Gera número sequencial para a entrada"""
        for vals in vals_list:
            if vals.get('name', 'Novo') == 'Novo':
                vals['name'] = self.env['ir.sequence'].next_by_code('controle.entrada.combustivel') or 'Novo'
        return super(EntradaCombustivel, self).create(vals_list)

    def action_confirmar(self):
        """Confirma a entrada e aumenta o estoque"""
        for record in self:
            if record.state != 'rascunho':
                raise ValidationError('Somente entradas em rascunho podem ser confirmadas!')

            # Verificar se não vai exceder a capacidade
            estoque = record.estoque_id
            novo_estoque = estoque.estoque_atual + record.litros

            if novo_estoque > estoque.capacidade_maxima:
                raise ValidationError(
                    f'A entrada de {record.litros:.2f}L excede a capacidade do tanque!\n'
                    f'Estoque atual: {estoque.estoque_atual:.2f}L\n'
                    f'Capacidade máxima: {estoque.capacidade_maxima:.2f}L\n'
                    f'Espaço disponível: {estoque.capacidade_maxima - estoque.estoque_atual:.2f}L'
                )

            # Aumentar o estoque
            estoque.write({
                'estoque_atual': novo_estoque
            })

            record.state = 'confirmado'

    def action_cancelar(self):
        """Cancela a entrada e remove do estoque se já estava confirmada"""
        for record in self:
            if record.state == 'confirmado':
                # Remover do estoque
                estoque = record.estoque_id
                estoque.write({
                    'estoque_atual': estoque.estoque_atual - record.litros
                })

            record.state = 'cancelado'

    def action_voltar_rascunho(self):
        """Volta a entrada para rascunho"""
        for record in self:
            if record.state == 'confirmado':
                raise ValidationError('Entradas confirmadas não podem voltar para rascunho! Cancele primeiro.')
            record.state = 'rascunho'
