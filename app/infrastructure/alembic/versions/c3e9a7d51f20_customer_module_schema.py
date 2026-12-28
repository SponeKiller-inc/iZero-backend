"""customer module schema

Revision ID: c3e9a7d51f20
Revises: 8d230054e239
Create Date: 2026-12-09 18:00:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'c3e9a7d51f20'
down_revision: str | None = '8d230054e239'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    # The former customer tables were dropped by the person module schema
    # (2ad45d7da7d9), so there is no data to carry over
    op.create_table('customers',
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column(
        'is_active',
        sa.Boolean(),
        server_default=sa.true(),
        nullable=False,
    ),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_customers'))
    )
    op.create_table('customer_persons',
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('customer_id', sa.Integer(), nullable=False),
    sa.Column('person_id', sa.Integer(), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(
        ['customer_id'],
        ['customers.id'],
        name=op.f('fk_customer_persons_customer_id_customers'),
        ondelete='CASCADE',
    ),
    sa.ForeignKeyConstraint(
        ['person_id'],
        ['persons.id'],
        name=op.f('fk_customer_persons_person_id_persons'),
        ondelete='CASCADE',
    ),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_customer_persons')),
    sa.UniqueConstraint(
        'customer_id',
        name=op.f('uq_customer_persons_customer_id'),
    )
    )
    # A customer can currently have only one bank account
    op.create_table('customer_bank_accounts',
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('customer_id', sa.Integer(), nullable=False),
    sa.Column('bank_account_id', sa.Integer(), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(
        ['bank_account_id'],
        ['bank_accounts.id'],
        name=op.f('fk_customer_bank_accounts_bank_account_id_bank_accounts'),
    ),
    sa.ForeignKeyConstraint(
        ['customer_id'],
        ['customers.id'],
        name=op.f('fk_customer_bank_accounts_customer_id_customers'),
        ondelete='CASCADE',
    ),
    sa.PrimaryKeyConstraint('id', name=op.f('pk_customer_bank_accounts')),
    sa.UniqueConstraint(
        'customer_id',
        name=op.f('uq_customer_bank_accounts_customer_id'),
    )
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('customer_bank_accounts')
    op.drop_table('customer_persons')
    op.drop_table('customers')
