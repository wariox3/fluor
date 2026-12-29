"""crea los catálogos mas_pais, mas_estado, mas_ciudad y mas_identificacion

Solo crea las tablas; los datos se cargan con `python -m app.modules.mas.cargar_catalogos`.

Revision ID: e25d6e7f8091
Revises: d14c5d6e7f80
Create Date: 2026-12-29

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'e25d6e7f8091'
down_revision: Union[str, Sequence[str], None] = 'd14c5d6e7f80'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'mas_pais',
        sa.Column('id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('nombre', sa.String(length=50), nullable=False),
        sa.Column('codigo', sa.String(length=10), nullable=True),
        sa.Column('estado_inactivo', sa.Boolean(), server_default=sa.false(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_table(
        'mas_estado',
        sa.Column('id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('nombre', sa.String(length=50), nullable=False),
        sa.Column('codigo', sa.String(length=10), nullable=True),
        sa.Column('pais_id', sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(['pais_id'], ['mas_pais.id']),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index(op.f('ix_mas_estado_pais_id'), 'mas_estado', ['pais_id'], unique=False)
    op.create_table(
        'mas_ciudad',
        sa.Column('id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('nombre', sa.String(length=50), nullable=False),
        sa.Column('codigo', sa.String(length=10), nullable=True),
        sa.Column('estado_id', sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(['estado_id'], ['mas_estado.id']),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index(op.f('ix_mas_ciudad_estado_id'), 'mas_ciudad', ['estado_id'], unique=False)
    op.create_index(op.f('ix_mas_ciudad_nombre'), 'mas_ciudad', ['nombre'], unique=False)
    op.create_table(
        'mas_identificacion',
        sa.Column('id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('nombre', sa.String(length=50), nullable=False),
        sa.Column('abreviatura', sa.String(length=10), nullable=True),
        sa.Column('codigo', sa.String(length=10), nullable=True),
        sa.Column('orden', sa.Integer(), server_default='0', nullable=False),
        sa.Column('tipo_persona_id', sa.Integer(), nullable=True),
        sa.Column('pais_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['pais_id'], ['mas_pais.id']),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index(op.f('ix_mas_identificacion_pais_id'), 'mas_identificacion', ['pais_id'], unique=False)


def downgrade() -> None:
    op.drop_table('mas_identificacion')
    op.drop_table('mas_ciudad')
    op.drop_table('mas_estado')
    op.drop_table('mas_pais')
