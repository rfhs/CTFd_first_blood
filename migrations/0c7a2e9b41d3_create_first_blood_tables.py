"""Create the first blood tables

Revision ID: 0c7a2e9b41d3
Revises:
Create Date: 2026-12-27

"""
import sqlalchemy as sa

from CTFd.plugins.migrations import get_all_tables

revision = "0c7a2e9b41d3"
down_revision = None
branch_labels = None
depends_on = None


def upgrade(op=None):
    tables = get_all_tables(op)

    if "first_blood_challenge" not in tables:
        op.create_table(
            "first_blood_challenge",
            sa.Column("id", sa.Integer(), nullable=False),
            sa.Column("first_blood_bonus", sa.JSON(), nullable=True),
            sa.ForeignKeyConstraint(["id"], ["challenges.id"], ondelete="CASCADE"),
            sa.PrimaryKeyConstraint("id"),
        )

    if "first_blood_award" not in tables:
        op.create_table(
            "first_blood_award",
            sa.Column("id", sa.Integer(), nullable=False),
            sa.Column("solve_id", sa.Integer(), nullable=True),
            sa.Column("solve_num", sa.Integer(), nullable=False),
            sa.ForeignKeyConstraint(["id"], ["awards.id"], ondelete="CASCADE"),
            sa.ForeignKeyConstraint(["solve_id"], ["solves.id"], ondelete="RESTRICT"),
            sa.PrimaryKeyConstraint("id"),
        )


def downgrade(op=None):
    op.drop_table("first_blood_award")
    op.drop_table("first_blood_challenge")
