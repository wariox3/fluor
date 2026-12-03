"""quita invertir_origen_destino y bloquear_operacion_cliente de mas_user_tenant_configuracion

Ya no hacen parte del proceso de guías del portal cliente.

Revision ID: d14c5d6e7f80
Revises: c03b4c5d6e7f
Create Date: 2026-11-25

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'd14c5d6e7f80'
down_revision: Union[str, Sequence[str], None] = 'c03b4c5d6e7f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

COLUMNAS = ['invertir_origen_destino', 'bloquear_operacion_cliente']


def upgrade() -> None:
    for nombre in COLUMNAS:
        op.drop_column('mas_user_tenant_configuracion', nombre)


def downgrade() -> None:
    for nombre in COLUMNAS:
        op.add_column('mas_user_tenant_configuracion', sa.Column(
            nombre, sa.Boolean(), nullable=False, server_default=sa.false()))
