
  create view customer360.public.stg_campaign_responses__dbt_tmp
    
    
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
        response_score,
        case 
            when response_type in ('Clicked', 'Converted') then true
            else false
        end as response_flag
    from source
)

select * from renamed
  );