{{ config(materialized='view') }}

with source as (
    select * from {{ source('raw', 'raw_product_catalog') }}
),

renamed as (
    select
        product_id,
        product_name,
        category,
        price::numeric,
        launch_date::date,
        esg_tag
    from source
)

select * from renamed

