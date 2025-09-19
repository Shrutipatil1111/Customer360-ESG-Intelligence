{{ config(materialized='view') }}

with source as (
    select * from {{ source('raw', 'raw_employee_actions') }}
),

renamed as (
    select
        action_id,
        employee_id,
        customer_id,
        action_timestamp::timestamp,
        action_type,
        action_notes
    from source
)

select * from renamed
