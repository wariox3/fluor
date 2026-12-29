"""crea per_perfil

Revision ID: f36e7f8091a2
Revises: e25d6e7f8091
Create Date: 2026-12-29

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'f36e7f8091a2'
down_revision: Union[str, Sequence[str], None] = 'e25d6e7f8091'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'per_perfil',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('usuario_id', sa.Integer(), nullable=False),
        sa.Column('identificacion_id', sa.Integer(), nullable=True),
        sa.Column('fecha_nacimiento', sa.Date(), nullable=True),
        sa.Column('celular', sa.String(length=20), nullable=True),
        sa.Column('ciudad_id', sa.Integer(), nullable=True),
        sa.Column('direccion', sa.String(length=120), nullable=True),
        sa.Column('barrio', sa.String(length=100), nullable=True),
        sa.Column('resumen', sa.Text(), nullable=True),
        sa.Column('fecha_creacion', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
        sa.Column('fecha_actualizacion', sa.DateTime(), server_default=sa.text('now()'), nullable=False),
        sa.ForeignKeyConstraint(['usuario_id'], ['auth_user.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['identificacion_id'], ['mas_identificacion.id']),
        sa.ForeignKeyConstraint(['ciudad_id'], ['mas_ciudad.id']),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('usuario_id'),
    )


def downgrade() -> None:
    op.drop_table('per_perfil')
