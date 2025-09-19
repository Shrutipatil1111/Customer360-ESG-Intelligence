
  create view "customer360"."public"."stg_campaign_responses__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_campaign_responses"
),

renamed as (
    select
        response_id,
        campaign_id,
        customer_id,
        response_timestamp::timestamp,
        response_type,
        response_score
    from source
)

select * from renamed
  );