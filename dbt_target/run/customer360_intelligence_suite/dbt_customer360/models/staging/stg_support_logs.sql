
  create view "customer360"."public"."stg_support_logs__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_support_logs"
),

renamed as (
    select
        log_id,
        customer_id,
        log_timestamp::timestamp as resolved_on,
        issue_type,
        sentiment_score,
        resolution_status
    from source
)

select * from renamed
  );