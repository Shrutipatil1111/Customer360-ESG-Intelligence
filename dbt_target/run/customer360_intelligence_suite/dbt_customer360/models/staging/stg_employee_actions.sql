
  create view "customer360"."public"."stg_employee_actions__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_employee_actions"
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
  );