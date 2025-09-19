
  create view "customer360"."public"."stg_transactions__dbt_tmp"
    
    
  as (
    

with source as (
    select * from "customer360"."public"."raw_transactions"
),

renamed as (
    select
        transaction_id,
        customer_id,
        transaction_date::date as txn_date,
        amount::numeric,
        product_category,
        payment_method,
        frequency_band
    from source
)

select * from renamed
  );