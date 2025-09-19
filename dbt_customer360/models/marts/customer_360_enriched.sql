{{ config(materialized='table') }}

with customer_base as (
    select * from {{ ref('customer_360') }}
),

rfm as (
    select
        customer_id,
        recency_score,
        frequency_score,
        monetary_score,
        rfm_score,
        rfm_segment
    from {{ ref('customer_segments') }}
)

select
    cb.*,
    rfm.recency_score,
    rfm.frequency_score,
    rfm.monetary_score,
    rfm.rfm_segment
from customer_base cb
left join rfm on cb.customer_id = rfm.customer_id
