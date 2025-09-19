{{ config(materialized='view') }}

with source as (
    select * from {{ source('raw', 'raw_customers') }}
),

renamed as (
    select
        customer_id,
        name,
        age,
        gender,
        location,
        esg_score,
        risk_segment
    from source
)

select * from renamed
