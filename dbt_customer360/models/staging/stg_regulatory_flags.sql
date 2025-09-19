{{ config(materialized='view') }}

with source as (
    select * from {{ source('raw', 'raw_regulatory_flags') }}
),

renamed as (
    select
        flag_id,
        customer_id,
        flag_timestamp::timestamp,
        flag_type,
        severity_score::numeric,
        flag_notes
    from source
)

select * from renamed
