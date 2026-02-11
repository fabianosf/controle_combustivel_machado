# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Abastecimento(models.Model):
    _name = 'controle.abastecimento'
    _description = 'Registro de Abastecimento'
    _order = 'data_hora desc'

    # Campos principais
    name = fields.Char(
        string='Número',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: 'Novo'
    )

    # Integração com equipamentos/placas (módulo fleet do Odoo)
    veiculo_id = fields.Many2one(
        'fleet.vehicle',
        string='Equipamento/Placa',
        required=True,
        help='Selecione o veículo ou equipamento que será abastecido'
    )

    placa = fields.Char(
        related='veiculo_id.license_plate',
        string='Placa',
        readonly=True,
        store=True
    )

    # Data e hora do abastecimento
    data_hora = fields.Datetime(
        string='Data e Hora',
        required=True,
        default=fields.Datetime.now,
        help='Data e hora do abastecimento'
    )

    # Horímetro/Odômetro
    horimetro_odometro = fields.Float(
        string='Horímetro/Odômetro',
        required=True,
        help='Valor atual do horímetro (equipamentos) ou odômetro (veículos) em km/horas'
    )

    tipo_medida = fields.Selection([
        ('odometro', 'Odômetro (Km)'),
        ('horimetro', 'Horímetro (Horas)')
    ], string='Tipo de Medida', default='odometro', required=True)

    # Litros, valor por litro, total
    litros = fields.Float(
        string='Litros',
        required=True,
        digits=(10, 2),
        help='Quantidade de litros abastecidos'
    )

    valor_por_litro = fields.Float(
        string='Valor por Litro (R$)',
        required=True,
        digits=(10, 2),
        help='Preço por litro do combustível'
    )

    valor_total = fields.Float(
        string='Valor Total (R$)',
        compute='_compute_valor_total',
        store=True,
        digits=(10, 2),
        help='Valor total do abastecimento (calculado automaticamente)'
    )

    # Usuário responsável e motorista
    usuario_responsavel_id = fields.Many2one(
        'res.users',
        string='Usuário Responsável',
        required=True,
        default=lambda self: self.env.user,
        help='Usuário que registrou o abastecimento'
    )

    motorista_id = fields.Many2one(
        'res.partner',
        string='Motorista',
        required=True,
        help='Motorista responsável pelo abastecimento'
    )

    # Estado do registro
    state = fields.Selection([
        ('rascunho', 'Rascunho'),
        ('confirmado', 'Confirmado'),
        ('cancelado', 'Cancelado')
    ], string='Status', default='rascunho', required=True)

    # Observações
    observacoes = fields.Text(string='Observações')

    # Campos de auditoria
    company_id = fields.Many2one(
        'res.company',
        string='Empresa',
        default=lambda self: self.env.company
    )

    @api.depends('litros', 'valor_por_litro')
    def _compute_valor_total(self):
        """Calcula automaticamente o valor total do abastecimento"""
        for record in self:
            record.valor_total = record.litros * record.valor_por_litro

    @api.constrains('litros')
    def _check_litros(self):
        """Valida se a quantidade de litros é positiva"""
        for record in self:
            if record.litros <= 0:
                raise ValidationError('A quantidade de litros deve ser maior que zero!')

    @api.constrains('valor_por_litro')
    def _check_valor_por_litro(self):
        """Valida se o valor por litro é positivo"""
        for record in self:
            if record.valor_por_litro <= 0:
                raise ValidationError('O valor por litro deve ser maior que zero!')

    @api.constrains('horimetro_odometro')
    def _check_horimetro_odometro(self):
        """Valida se o horímetro/odômetro é positivo"""
        for record in self:
            if record.horimetro_odometro < 0:
                raise ValidationError('O horímetro/odômetro não pode ser negativo!')

    @api.model_create_multi
    def create(self, vals_list):
        """Gera número sequencial para o abastecimento"""
        for vals in vals_list:
            if vals.get('name', 'Novo') == 'Novo':
                vals['name'] = self.env['ir.sequence'].next_by_code('controle.abastecimento') or 'Novo'
        return super(Abastecimento, self).create(vals_list)

    def action_confirmar(self):
        """Confirma o abastecimento e reduz o estoque"""
        for record in self:
            if record.state != 'rascunho':
                raise ValidationError('Somente abastecimentos em rascunho podem ser confirmados!')

            # Buscar o estoque de combustível
            estoque = self.env['controle.estoque.combustivel'].search([], limit=1)
            if not estoque:
                raise ValidationError('Estoque de combustível não encontrado! Configure o estoque primeiro.')

            # Verificar se há combustível suficiente
            if estoque.estoque_atual < record.litros:
                raise ValidationError(
                    f'Estoque insuficiente! Disponível: {estoque.estoque_atual:.2f}L - Necessário: {record.litros:.2f}L'
                )

            # Reduzir o estoque
            estoque.write({
                'estoque_atual': estoque.estoque_atual - record.litros
            })

            record.state = 'confirmado'

    def action_cancelar(self):
        """Cancela o abastecimento e devolve ao estoque se já estava confirmado"""
        for record in self:
            if record.state == 'confirmado':
                # Devolver ao estoque
                estoque = self.env['controle.estoque.combustivel'].search([], limit=1)
                if estoque:
                    estoque.write({
                        'estoque_atual': estoque.estoque_atual + record.litros
                    })

            record.state = 'cancelado'

    def action_voltar_rascunho(self):
        """Volta o abastecimento para rascunho"""
        for record in self:
            if record.state == 'confirmado':
                raise ValidationError('Abastecimentos confirmados não podem voltar para rascunho! Cancele primeiro.')
            record.state = 'rascunho'
