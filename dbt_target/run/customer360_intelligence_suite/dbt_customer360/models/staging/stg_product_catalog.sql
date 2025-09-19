
  create view "customer360"."public"."stg_product_catalog__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_product_catalog"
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
  );