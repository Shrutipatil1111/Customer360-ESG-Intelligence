
  create view "customer360"."public"."stg_web_activity__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_web_activity"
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
  );