{{ config(materialized='view') }}

with source as (
    select * from {{ source('raw', 'raw_web_activity') }}
),

renamed as (
    select
        session_id,
        customer_id,
        session_start::timestamp,
        session_duration::int,
        activity_type,
        device_type
    from source
)

select * from renamed
