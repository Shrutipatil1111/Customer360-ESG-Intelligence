
  create view "customer360"."public"."stg_customers__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_customers"
),

renamed as (
    select
        customer_id,
        name,
        age,
        gender,
        location,
        esg_score,
        risk_segment
    from source
)

select * from renamed
  );