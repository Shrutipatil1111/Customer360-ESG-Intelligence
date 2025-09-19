
  create view "customer360"."public"."stg_regulatory_flags__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_regulatory_flags"
),

renamed as (
    select
        flag_id,
        customer_id,
        flag_timestamp::timestamp,
        flag_type,
        severity_score::numeric,
        flag_notes
    from source
)

select * from renamed
  );