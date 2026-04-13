"""split_weather_and_precip

Revision ID: dfef94e3a808
Revises: 
Create Date: 2026-04-13 18:18:45.229448

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'dfef94e3a808'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'precipitations',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('weather_data_id', sa.Integer(), sa.ForeignKey('weather_data.id'), nullable=False),
        sa.Column('precip_mm', sa.Float()),
        sa.Column('humidity', sa.Integer()),
        sa.Column('cloud', sa.Integer()),
        sa.Column('condition_text', sa.String(255)),
        sa.Column('is_good_to_go', sa.Boolean())
    )

    op.execute("""
        INSERT INTO precipitations (weather_data_id, precip_mm, humidity, cloud, condition_text, is_good_to_go)
        SELECT 
            id, 
            precip_mm, 
            humidity, 
            cloud, 
            condition_text,
            CASE 
                WHEN precip_mm > 0.5 
                     OR condition_text ILIKE '%Rain%' 
                     OR condition_text ILIKE '%Thunderstorm%' 
                     OR condition_text ILIKE '%Snow%'
                THEN false 
                ELSE true 
            END
        FROM weather_data;
    """)

    op.drop_column('weather_data', 'precip_mm')
    op.drop_column('weather_data', 'humidity')
    op.drop_column('weather_data', 'cloud')
    op.drop_column('weather_data', 'condition_text')


def downgrade() -> None:
    op.add_column('weather_data', sa.Column('precip_mm', sa.Float()))
    op.add_column('weather_data', sa.Column('humidity', sa.Integer()))
    op.add_column('weather_data', sa.Column('cloud', sa.Integer()))
    op.add_column('weather_data', sa.Column('condition_text', sa.String(255)))
    
    op.execute("""
        UPDATE weather_data w
        SET precip_mm = p.precip_mm,
            humidity = p.humidity,
            cloud = p.cloud,
            condition_text = p.condition_text
        FROM precipitations p
        WHERE w.id = p.weather_data_id;
    """)
    
    op.drop_table('precipitations')