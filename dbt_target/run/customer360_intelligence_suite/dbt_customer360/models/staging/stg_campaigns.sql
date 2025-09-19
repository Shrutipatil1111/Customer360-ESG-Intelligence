
  create view "customer360"."public"."stg_campaigns__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_campaigns"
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
  );