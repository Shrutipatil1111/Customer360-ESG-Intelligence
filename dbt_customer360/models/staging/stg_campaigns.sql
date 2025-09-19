{{ config(materialized='view') }}

with source as (
    select * from {{ source('raw', 'raw_campaigns') }}
),

renamed as (
    select
        campaign_id,
        campaign_name,
        start_date::date,
        end_date::date,
        channel,
        target_segment,
        product_ids
    from source
)

select * from renamed
